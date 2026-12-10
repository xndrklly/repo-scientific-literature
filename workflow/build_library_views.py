"""Generate Obsidian views from PUBLICATIONS.json and verify retained PDFs."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
records = json.loads((ROOT / 'PUBLICATIONS.json').read_text(encoding='utf-8'))
assert len(records) == len({r['key'] for r in records})
assert len(records) == len({r['target_path'].casefold() for r in records})
counts = Counter(r['status'] for r in records)
log = ['# PDF acquisition log', '', f'{len(records)} indexed publications. '
       f"{counts['verified']} verified files, {counts['manual']} unresolved after attempts, "
       f"{counts['pending']} pending.", '',
       'The manifest records candidate URLs, individual attempts, file paths, versions, page counts and SHA-256. '
       'File verification checks identity and readability. The scientific QA log records claim-level review.', '',
       '| Key | Status | Copy | Pages | Source |', '|---|---|---|---:|---|']
queue = ['# Manual PDF retrieval queue', '',
         'Search MIT Libraries by DOI or title. Confirm title page, author order, article span and supplements. '
         'Save the authorized copy at the specified path, record its provenance and compute SHA-256 before updating '
         'the manifest and regenerating these views. Retain manuscript and journal distinctions.', '',
         '| Key | Primary record | Latest acquisition outcome | Target |', '|---|---|---|---|']
links = ['', '## Local full-text library', '',
         'See [[PDF_ACQUISITION_LOG]], [[MANUAL_PDF_RETRIEVAL]], [[SCIENTIFIC_QA_LOG]] and [publication manifest](PUBLICATIONS.json).', '',
         '| Key | PDF | Copy |', '|---|---|---|']
hashes = set()
for record in records:
    key = record['key']
    status = record['status']
    version = record.get('version', '')
    link = ''
    source = ''
    if status == 'verified':
        path = ROOT / record['file']
        digest = sha256(path.read_bytes()).hexdigest()
        assert digest == record['sha256'] and digest not in hashes, key
        hashes.add(digest)
        link = f"[PDF]({record['file']})"
        source = f"[Source]({record['source_url']})"
        links.append(f'| `{key}` | {link} | {version} |')
        if record['note']:
            note = ROOT / record['note']
            body = note.read_text(encoding='utf-8')
            block = f"<!-- local-pdf -->\nLocal copy · [PDF](../{record['file']}) ({version}).\n"
            marker = r'(?m)^<!-- local-pdf -->\nLocal copy · [^\n]+\n?'
            if re.search(marker, body):
                body = re.sub(marker, lambda match: block, body, count=1)
            else:
                body = body.rstrip() + '\n\n' + block
            note.write_text(body, encoding='utf-8')
    else:
        attempts = record['attempts']
        reason = attempts[-1]['outcome'] if attempts else 'No direct PDF attempt recorded'
        reason = reason.replace('|', '/').replace('\n', ' ')
        queue.append(f"| `{key}` | [Record]({record['primary_url']}) | {reason} | `{record['target_path']}` |")
    log.append(f"| `{key}` | {status} | {link} {version} | {record.get('pages','')} | {source} |")
for name, lines in [('PDF_ACQUISITION_LOG', log), ('MANUAL_PDF_RETRIEVAL', queue)]:
    (ROOT / f'{name}.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
index = ROOT / 'LITERATURE_INDEX.md'
original = index.read_text(encoding='utf-8')
generated = '\n'.join(links).lstrip() + '\n'
section = r'(?ms)^## Local full-text library\n.*?(?=^## |\Z)'
if re.search(section, original):
    updated = re.sub(section, lambda match: generated + '\n', original, count=1)
else:
    updated = original.rstrip() + '\n\n' + generated
index.write_text(updated.rstrip() + '\n', encoding='utf-8')
print(dict(counts))
