---
citekey: kratzert2019
year: 2019
tags:
  - paper-note
  - hydrology
---

# Towards learning universal, regional, and local hydrological behaviors via machine learning applied to large-sample datasets

## Bibliographic record

Kratzert, Frederik; Klotz, Daniel; Shalev, Guy; Klambauer, Günter; Hochreiter, Sepp; Nearing, Grey (2019). **Towards learning universal, regional, and local hydrological behaviors via machine learning applied to large-sample datasets**. Hydrology and Earth System Sciences 23(12), 5089–5110. [Primary record](https://doi.org/10.5194/hess-23-5089-2019)

## Evidence basis

Full text, version of record, §§2–4 and results tables. [Source assessed](https://hess.copernicus.org/articles/23/5089/2019/hess-23-5089-2019.pdf)

## Research question

Can one data-driven model learn common and catchment-specific runoff behavior across many basins?

## Principal contributions

Entity-aware LSTM combines dynamic meteorological inputs with static catchment attributes and shares parameters across basins.

## Mathematical foundations

The input gate depends on static attributes, while the other gates use dynamic inputs and recurrent state. The hydrological objective balances errors across basins using basin-specific runoff variance scales. $\mathrm{NSE}=1-\sum_t(q_t-\hat q_t)^2/\sum_t(q_t-\bar q)^2$ measures skill against a mean-flow reference.

## Methodology

Train on multiple basins at once and evaluate runoff and hydrologic signatures. Compare models with and without static catchment inputs and analyze learned embeddings.

## Experimental design

Use 531 CAMELS basins and compare with regional and locally calibrated hydrological models. Include sensitivity tests using perturbed catchment attributes.

## Main results

Pooled LSTMs outperform the study’s comparison models on aggregate NSE. In §3.2 the EA-LSTM ensemble mean prediction reaches median NSE 0.74 versus 0.53 for mHM on the comparable basin subset. Static attributes support representation of catchment differences. EA-LSTM and conventional LSTM have similar performance when both see relevant attributes.

## Limitations and assumptions

Regional observational coverage and split design constrain inference. Static attributes may encode climate proxies and may change under land use or management. Pooled training differs from transferable pretraining.

## Reproducibility

Paper supplies data and code availability. Reproduce periods, forcing product, basin list, normalization and all comparison protocols. [Code](https://github.com/kratzert/ealstm_regional_modeling)

## Relevance to groundwater and environmental modeling

A pooled well forecaster with static hydrogeology is a low-cost baseline. Use aquifer or spatial blocks to probe genuine transfer.

## Connections

CAMELS supplies data and attributes. [[nearing2024]] strengthens held-out catchment evidence for extremes. [[wunsch2021]] illustrates well forecasting with architectures trained for a regional dataset.

## Questions for independent study

What changes under a leave-region-out split? Can static attributes leak information if computed from periods used for testing?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/hydrology/Kratzert_2019_RegionalHydrology.pdf) (version of record).
