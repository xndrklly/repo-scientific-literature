---
citekey: nearing2024
year: 2024
tags:
  - paper-note
  - hydrology
---

# Global prediction of extreme floods in ungauged watersheds

## Bibliographic record

Nearing, Grey; Cohen, Deborah; Dube, Vusumuzi; Gauch, Martin; Gilon, Oren; Harrigan, Shaun; Hassidim, Avinatan; Klotz, Daniel; Kratzert, Frederik; Metzger, Asher; Nevo, Sella; Pappenberger, Florian; Prudhomme, Christel; Shalev, Guy; Shenzis, Shlomo; Tekalign, Tadele Yednkachw; Weitzner, Dana; Matias, Yossi (2024). **Global prediction of extreme floods in ungauged watersheds**. Nature 627(8004), 559–563. [Primary record](https://doi.org/10.1038/s41586-024-07145-1)

## Evidence basis

Full text, Nature version of record, Methods, extended data and availability statements. [Source assessed](https://www.nature.com/articles/s41586-024-07145-1.pdf)

## Research question

How well can a shared model predict extreme river flows where no local discharge observations were used in training?

## Principal contributions

Global learning system and gauge holdout design provide evidence for riverine flood forecasts in ungauged basins.

## Mathematical foundations

A sequence model maps meteorology and static watershed attributes to streamflow forecasts. Return-period thresholds convert hydrographs to events; precision and recall assess false alarms and misses. Estimated return levels contribute additional uncertainty.

## Methodology

Train on global multi-basin data and evaluate predictions at withheld gauges. Contrast with GloFAS and study event thresholds and forecast lead time.

## Experimental design

Cross-validation over 4,089 evaluation gauges, performance by return period and lead time, plus analysis of geographic data gaps. Lead-zero comparator has different information timing.

## Main results

Reports up to five-day lead reliability similar to or better than GloFAS nowcasts for studied extreme riverine events and use in a public early-warning system.

## Limitations and assumptions

Gauge coverage is geographically biased, neighboring basins can share climate and upstream information, and extreme return levels are uncertain. Riverine flow skills do not directly imply inundation or groundwater flood performance.

## Reproducibility

Main text describes data and code availability and distinguishes open datasets and forecast outputs from production implementation. Replication depends on gauge licenses, exact splits and forcing snapshots. [Released models](https://doi.org/10.5281/zenodo.10397664)

## Relevance to groundwater and environmental modeling

Adapt evaluation to held-out aquifers and threshold events. Account for latency of weather, pumping and monitoring inputs.

## Connections

Extends the large-sample hydrology framing of [[kratzert2019]]. [[price2025]] offers ensemble evaluation ideas for calibrating warnings.

## Questions for independent study

How would stricter upstream/downstream grouping or disjoint climatic regimes change effective sample size and reported transfer?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/hydrology/Nearing_2024_UngaugedFloods.pdf) (publisher copy).
