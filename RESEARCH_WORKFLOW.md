# Ongoing literature workflow

Run weekly with a dated search cutoff and retain the exact query, provider, filters and rationale for every screened item. Use [[RESEARCH_LOG]] for run history and [[READING_QUEUE]] for ownership and status. Track search, screening, reading and replication as separate milestones.

## Discovery

| Channel | Use |
|---|---|
| Crossref and DataCite | Version of record, DOI registration and relations, dataset and code identifiers. |
| OpenAlex and Semantic Scholar | Forward citations, related work, historical discovery and dedup candidates. Verify findings against primary sources. |
| arXiv (cs.LG, math.NA, physics.comp-ph, physics.ao-ph, stat.ML), EarthArXiv, ESS Open Archive | Early results and exact version history. Check journal or conference status independently. |
| AGU, EGU, AMS, IEEE and ACM; publisher feeds; USGS, ECMWF and Copernicus repositories | Primary records, application journals, forecast documentation and code/data. |
| NeurIPS, ICML, ICLR, JMLR, SIAM Journal on Scientific Computing, Journal of Computational Physics, Computer Methods in Applied Mechanics and Engineering | Core ML, operator learning, numerical baselines and datasets. |
| Hydrology and Earth System Sciences, Water Resources Research, Advances in Water Resources, Groundwater, Hydrogeology Journal, Geoscientific Model Development, Journal of Hydrology, Weather and Forecasting, Nature and Science | Hydrology, process models, benchmark data and Earth system deployment. |

### Saved query templates

Adapt Boolean syntax per provider. Run focused terms as well as broad terms and include older work via backward citation chasing.

- `("foundation model" OR "pretrained operator" OR "multi-physics pretraining") AND ("partial differential equation" OR "scientific machine learning" OR "surrogate")`
- `("neural operator" OR "DeepONet" OR "Fourier neural operator") AND ("operator generalization" OR "mesh transfer" OR extrapolation OR "boundary conditions" OR "physics-informed fine-tuning")`
- `("Earth system" OR geophysical OR weather OR climate) AND ("foundation model" OR "representation learning" OR "self-supervised") AND (transfer OR calibration OR benchmark)`
- `(groundwater OR aquifer OR hydrogeology OR "river-aquifer") AND (transfer OR surrogate OR "inverse problem" OR "physics-informed" OR "uncertainty quantification")`
- `("ungauged basins" OR "well forecasting" OR "groundwater level") AND (regionalization OR "negative transfer" OR ensemble OR calibration)`

## Screen, resolve and verify

1. Save minimal records with one row per search hit, including discovery date, ID, title, first author, evidence type, and query. Retain exclusions with short reason.
2. Include papers with an identifiable scientific task and either conceptual novelty, rigorous benchmark evidence, high reusability, or direct research relevance. Exclude incidental use of “foundation,” unsourced claims, chat-only literature summaries, and papers duplicating evidence. Re-screen major revisions.
3. Normalize DOI case and remove URL prefixes, normalize arXiv ID base and record version separately. Match exact identifiers first. Then compare Unicode-normalized title tokens, first author, year and venue. Check bibliographic relationships and preprint/full publication manually when titles change. Keep a canonical key and aliases. Keep separate only genuinely distinct work.
4. Verify author order, title, venue, year, volume/pages or article number using publisher or proceedings plus registry when available. Open primary links and test claim-specific sections, tables and supplementary material. Record availability, version, access date, and separate publication year from online-first year.
5. Read methods before citing numbers. Check leakage, splits, data and baseline parity, sample dependence, uncertainties and error bars, assumptions, dataset and code availability, and whether compute claims include training. Use “full text,” “precursor full text,” “abstract only” or “metadata only.” Never promote a claim based on an inaccessible table.
6. Update BibTeX, index, queue and note together. Record revised evidence and version changes in the log. Check duplicate keys, URLs and wikilinks. Preserve older assessments when a material revision changes a claim.

## Prioritize and assess

Score independently from 0 to 2 on **relevance**, **novel methodological contribution**, **evidence quality**, **reproducibility**, and **learning or decision value**. Rank by sum. Use prerequisites and imminent experiment decisions as ordering overrides and record why. Use 8–10 for priority full-text read, 5–7 for targeted methods or benchmark skim, and 0–4 for watch or archive. Give foundational theory credit for proofs and precise assumptions. For contested claims, grade evidence based on the specific comparator, shift, metric and independence rather than venue or citation count.

Record study version, task, inputs, target, model, split unit, shared sources, baselines, metrics, uncertainty, compute, supported claim, weakest assumption and significance score. Cross-link notes for common methods, assumptions or shared benchmarks. Maintain a finite active queue and pull dependencies first.

## Weekly briefing template

```markdown
# Weekly literature briefing · YYYY-MM-DD
- Coverage: search window, sources, query changes, hits, deduplicated and screened records, exclusions.
- Research decisions: what changed in the working plan and which evidence changed it.
- Priority additions: verified citation, full-text status, core result, claim boundary, code/data, next action.
- Frontier signals: preprints, conflicting findings, replications, and judgments with uncertainty.
- Groundwater relevance: data, benchmark, physical diagnostic, and candidate experiment.
- Reading queue: next three items, dependencies, and deferred items with reasons.
- Open checks: blocked sources, version mismatches, unresolved claims, and exact follow-up.
```


## Local acquisition and verification

Start from [[PUBLICATION_SCREENING]]. The citation key joins BibTeX, index, notes and the [publication manifest](PUBLICATIONS.json). Store one primary local copy per work under the primary topic using `FirstAuthor_Year_ShortTitle.pdf`. Record publication and PDF versions independently. Record supplementary files and precursors as distinct assets if retained. Keep [[MANUAL_PDF_RETRIEVAL]] for access or identity exceptions.

Run `python -B workflow/acquire_pdfs.py` with authorized internet access, curl and PyMuPDF (install in the active environment or `workflow/.deps`). Declare public PDF candidates in `workflow/pdf_sources.json` by citation key, topic, filename stem and preferred source order. The script processes serially, verifies checksums on existing copies and saves the manifest per completed item. Review version or identity failures before retrying. Use `python -B workflow/build_library_views.py` to verify local hashes and regenerate the index PDF table, note links and retrieval views. Record any manual authenticity or completeness checks in [[SCIENTIFIC_QA_LOG]].

## Weekly discovery and monthly synthesis

Weekly, record start and cutoff dates, queries and result limits. Search concept and application streams, check revisions and follow citations from selected work. Apply the screening protocol, retain reasons for exclusions, and acquire and assess only the items that affect decisions or learning priorities. Use the weekly briefing template above and promote the next three reading tasks.

Monthly, compare this month's evidence with the previous synthesis by question, comparator, split, shift and metric. Contrast convergent and contradictory results. State which claims rely on the same benchmark and what remains unreplicated. Record material additions or corrections in [[SCIENTIFIC_QA_LOG]]. Revise [[RESEARCH_OPPORTUNITIES]] and [[READING_QUEUE]] when evidence changes priority. End with an unresolved issue that could be tested and the exact evidence that would change the judgment.
