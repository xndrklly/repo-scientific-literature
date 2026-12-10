"""Fetch public PDF copies listed for the publications in the bibliography."""

import hashlib
import json
import re
import subprocess
import tempfile
import time
import unicodedata
import sys
import argparse
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / 'PUBLICATIONS.json'
DATA = Path(__file__).with_name('pdf_sources.json')
DATE = datetime.now().date().isoformat()
sys.path.insert(0, str(Path(__file__).with_name('.deps')))
import pymupdf

def norm(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', value.casefold()) if c.isascii() and c.isalnum())

def save(records):
    pending = MANIFEST.with_suffix('.tmp')
    pending.write_text(json.dumps(records, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    pending.replace(MANIFEST)

def main(only, refresh):
    sources = json.loads(DATA.read_text(encoding='utf-8'))
    bib = (ROOT / 'bibliography.bib').read_text(encoding='utf-8')
    index = (ROOT / 'LITERATURE_INDEX.md').read_text(encoding='utf-8')
    previous = {r['key']: r for r in json.loads(MANIFEST.read_text(encoding='utf-8'))} if MANIFEST.exists() else {}
    records = []
    for key, body in re.findall(r'^@\w+\{(\w+),\n(.*?)^\}', bib, re.M | re.S):
        entry = dict(re.findall(r'^\s*(\w+)\s*=\s*\{(.*)\},?$', body, re.M))
        topic, short, *candidates = sources[key]
        author = re.sub(r'[{}]', '', entry['author'].split(' and ')[0])
        author = author.split(',')[0] if ',' in author else author.split()[-1]
        filename_author = ''.join(c for c in unicodedata.normalize('NFKD', author) if c.isascii() and c.isalpha())
        path = f"pdfs/{topic}/{filename_author}_{entry['year']}_{short}.pdf"
        note = f'papers/{key}.md'
        record = dict(key=key, title=entry['title'].strip('{}'), authors=entry['author'], year=int(entry['year']), doi=entry.get('doi'), arxiv=entry.get('eprint'), primary_url=entry['url'], topic=topic, note=note if (ROOT/note).exists() else None, target_path=path, status='pending', candidates=[], attempts=[])
        for version, url in candidates:
            record['candidates'].append(dict(version=version,url=url))
        audit = re.search(r'^- \x60'+key+r'\x60 .+$', index, re.M)
        ids = re.findall(r'arxiv\.org/abs/(\d+\.\d+(?:v\d+)?)', audit[0] if audit else '')
        for id_ in dict.fromkeys([*ids, *([entry['eprint']] if entry.get('eprint') else [])]):
            candidate = dict(version='arXiv manuscript',url='https://arxiv.org/pdf/'+id_)
            if not any(c['url'].split('/')[-1].split('v')[0] == id_.split('v')[0] and 'arxiv.org/pdf' in c['url'] for c in record['candidates']):
                record['candidates'].append(candidate)
        old = previous.get(key, {})
        record['attempts'] = old.get('attempts', [])
        record['status'] = old.get('status', 'pending')
        if old.get('status') == 'verified':
            if not (ROOT/old['file']).is_file():
                raise FileNotFoundError(old['file'])
            digest = hashlib.sha256((ROOT/old['file']).read_bytes()).hexdigest()
            if digest != old['sha256']:
                raise ValueError(f'Checksum mismatch for {key}')
            record.update({k: old[k] for k in ('status','file','sha256','bytes','pages','source_url','version','checks','attempts')})
            if 'full_text_indicators' in old:
                record['full_text_indicators'] = old['full_text_indicators']
        records.append(record)
    save(records)
    for record in records:
        if record['status'] == 'verified':
            continue
        if only and record['key'] not in only:
            continue
        tried = {a['url'] for a in record['attempts']}
        for candidate in record['candidates']:
            url = candidate['url']
            if url in tried and not refresh:
                continue
            with tempfile.TemporaryDirectory(dir=ROOT/'pdfs') as temp:
                stage = Path(temp)/'publication.pdf'
                if urlsplit(url).scheme != 'https':
                    raise ValueError(url)
                cmd = ['curl.exe','--silent','--show-error','--fail','--location','--proto','=https','--proto-redir','=https','--max-time','24','--max-filesize','100000000','--output',str(stage),'--write-out','%{url_effective}\n%{http_code}',url]
                fetch = subprocess.run(cmd,capture_output=True,text=True)
                parts = fetch.stdout.splitlines()
                attempt = dict(date=DATE,url=url, outcome=fetch.stderr.strip() or (parts[-1] if parts else 'no response'))
                record['attempts'].append(attempt)
                if fetch.returncode or not stage.is_file():
                    time.sleep(1)
                    continue
                raw = stage.read_bytes()
                try:
                    with pymupdf.open(stage) as pdf:
                        if pdf.is_repaired or pdf.needs_pass:
                            raise ValueError('PDF requires repair or a password')
                        page_text = [page.get_text() for page in pdf]
                        pages = len(pdf)
                        for i in {0, pages // 2, pages - 1}:
                            pdf[i].get_pixmap(matrix=pymupdf.Matrix(0.5, 0.5))
                except (RuntimeError, ValueError, IndexError) as error:
                    attempt['outcome'] = str(error)
                    continue
                front = norm(' '.join(page_text[:5] if record['key'] == 'langevin2017' else page_text[:2])[:16000])
                title = norm(record['title'])
                names = [re.sub(r'[{}]', '', name) for name in record['authors'].split(' and ') if name != 'others']
                surnames = [norm(name.split(',')[0] if ',' in name else name) for name in names]
                found = sum(bool(name and name in front) for name in surnames)
                header = b'%PDF-' in raw[:1024]
                trailer = b'%%EOF' in raw
                if not header or not trailer or pages < 2 or len(norm(''.join(page_text))) < 1000 or title not in front or found != len(surnames):
                    attempt['outcome'] = f'identity or readability gate failed (title={title in front}, authors={found}/{len(surnames)}, pages={pages}, header={header}, EOF={trailer})'
                    time.sleep(1)
                    continue
                target = ROOT/record['target_path']
                target.parent.mkdir(parents=True,exist_ok=True)
                digest = hashlib.sha256(raw).hexdigest()
                if target.exists():
                    if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
                        raise FileExistsError(target)
                else:
                    stage.rename(target)
                attempt['outcome'] = 'verified'
                record.update(status='verified',file=record['target_path'],sha256=digest,bytes=len(raw),pages=pages,source_url=parts[0],version=candidate['version'],checks='Title and all named bibliography surnames in opening pages; all-page text extraction, sample render, page count and PDF EOF; SHA-256. Editorial completeness and version comparison are separate QA.')
                break
        if record['status'] != 'verified':
            record['status'] = 'manual'
        save(records)
        print(record['key'], record['status'], flush=True)
        time.sleep(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('keys', nargs='*', help='Only acquire these citation keys')
    parser.add_argument('--refresh', action='store_true', help='Retry failed URLs')
    args = parser.parse_args()
    (ROOT/'pdfs').mkdir(exist_ok=True)
    main(set(args.keys), args.refresh)
