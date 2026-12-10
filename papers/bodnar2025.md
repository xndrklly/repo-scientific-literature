---
citekey: bodnar2025
year: 2025
tags:
  - paper-note
  - earth-foundation
---

# A foundation model for the Earth system

## Bibliographic record

Bodnar, Cristian; Bruinsma, Wessel P.; Lucic, Ana; Stanley, Megan; Allen, Anna; Brandstetter, Johannes; Garvan, Patrick; Riechert, Maik; Weyn, Jonathan A.; Dong, Haiyu; Gupta, Jayesh K.; Thambiratnam, Kit; Archibald, Alexander T.; Wu, Chun-Chieh; Heider, Elizabeth; Welling, Max; Turner, Richard E.; Perdikaris, Paris (2025). **A foundation model for the Earth system**. Nature 641(8065), 1180–1187. [Primary record](https://doi.org/10.1038/s41586-025-09005-y)

## Evidence basis

Full text, Nature version of record, Methods and main task-specific comparisons. [Source assessed](https://www.nature.com/articles/s41586-025-09005-y.pdf)

## Research question

Can broad geophysical pretraining support several high-resolution Earth forecasting tasks with task adaptation?

## Principal contributions

Aurora uses a 3D latent encoding, a multiscale transformer backbone, heterogeneous geophysical pretraining and downstream fine-tuning.

## Mathematical foundations

A Perceiver-style encoder maps heterogeneous variables and levels into latent tokens. A forecast head decodes target variables. Weighted next-state error is optimized, then successive steps support rollout. Task-specific fine-tuning adapts variables, grids and dynamics.

## Methodology

Pretrain with a mixture of reanalysis, forecasts and other geophysical products. Fine-tune by prediction task, including separate procedures for longer rollouts.

## Experimental design

Evaluate air pollution, ocean waves, tropical cyclone tracks and high-resolution weather against specialized operational forecasts and analyses. Supplement compares some pretrained and scratch models.

## Main results

Reports competitive or improved skill for many targets in each demonstrated domain and high-resolution deterministic weather improvements on 92% of assessed targets in its specified comparison.

## Limitations and assumptions

Tasks rely on task-specific supervision and verification products. Rare hazards, tail calibration, long-term conservation and groundwater dynamics require separate evaluation. Inference timing excludes pretraining and production data assimilation.

## Reproducibility

Version of record provides data and code availability sections and points to model resources. Exact end-to-end reproduction depends on access to meteorological products, compute and data versions. [Code and weights](https://github.com/microsoft/aurora)

## Relevance to groundwater and environmental modeling

Use atmospheric or land predictions as uncertain covariates for groundwater modeling. Study errors introduced by downscaling and by unmodeled local abstraction.

## Connections

[[nguyen2023]] offers an earlier Earth foundation baseline. [[price2025]] provides a distributional forecast comparator. ERA5 documents the upstream reanalysis.

## Questions for independent study

Compare shared pretraining with one specialized model at equal downstream data and inference cost. Which task results verify against observations versus analysis products?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/earth-system/Bodnar_2025_Aurora.pdf) (publisher copy).
