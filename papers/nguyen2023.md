---
citekey: nguyen2023
year: 2023
tags:
  - paper-note
  - earth-foundation
---

# ClimaX: A foundation model for weather and climate

## Bibliographic record

Nguyen, Tung; Brandstetter, Johannes; Kapoor, Ashish; Gupta, Jayesh K.; Grover, Aditya (2023). **ClimaX: A foundation model for weather and climate**. International Conference on Machine Learning. [Primary record](https://proceedings.mlr.press/v202/nguyen23a.html)

## Evidence basis

Full text, arXiv:2301.10343 v5, §§4–6 and appendices, with ICML record. [Source assessed](https://arxiv.org/pdf/2301.10343v5)

## Research question

Can a common backbone learn across heterogeneous model datasets and adapt to both weather and climate tasks?

## Principal contributions

ClimaX uses variable-specific patch tokenization and attention-based aggregation across variables, allowing the encoder to receive different variable sets.

## Mathematical foundations

For patch $p$, encode each available variable into a token $z_{p,v}$. A learned query pools along $v$, then spatial attention operates across $p$. The training objective uses latitude-weighted prediction errors on a regular latitude–longitude grid.

## Methodology

Pretrain on CMIP6-derived states using self-supervised forecasting. Adapt to weather forecasting, subseasonal settings and climate projections with task-specific heads or tuning.

## Experimental design

Multiple datasets and tasks, including ClimateBench and reanalysis-derived forecasting. Ablations compare pretraining and modeling choices. Some weather comparisons use coarse grids.

## Main results

Reports strong ClimateBench results and competitive model baselines on tested weather tasks. The appendix records IFS advantages at short lead times in a coarse comparison.

## Limitations and assumptions

CMIP6 and reanalysis differ from direct observations and future regimes. Aggregation over variable sets cannot make unobserved states identifiable. Short-range skill and long-horizon climate fidelity require different evaluation.

## Reproducibility

Source and training recipes are referenced. Test downloads, dataset versions, latitude weights, regridding, and climate-model genealogy before interpreting gains. [Code](https://github.com/microsoft/ClimaX)

## Relevance to groundwater and environmental modeling

A variable-aggregation pattern may help fuse data sources with differing variables and spatial support; local hydrogeology still requires grounded inputs.

## Connections

[[he2022]] uses a different form of self-supervision. [[bodnar2025]] extends transfer across geophysical forecast datasets and tasks.

## Questions for independent study

Which climate fields deserve area weighting? Design a climate-model-family holdout and explain why it changes the baseline.

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/earth-system/Nguyen_2023_ClimaX.pdf) (conference proceedings).
