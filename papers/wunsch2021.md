---
citekey: wunsch2021
year: 2021
tags:
  - paper-note
  - groundwater
---

# Groundwater level forecasting with artificial neural networks: a comparison of long short-term memory (LSTM), convolutional neural networks (CNNs), and non-linear autoregressive networks with exogenous input (NARX)

## Bibliographic record

Wunsch, Andreas; Liesch, Tanja; Broda, Stefan (2021). **Groundwater level forecasting with artificial neural networks: a comparison of long short-term memory (LSTM), convolutional neural networks (CNNs), and non-linear autoregressive networks with exogenous input (NARX)**. Hydrology and Earth System Sciences 25(3), 1671–1687. [Primary record](https://doi.org/10.5194/hess-25-1671-2021)

## Evidence basis

Full text, HESS version of record, §§2–5 and availability statement. [Source assessed](https://hess.copernicus.org/articles/25/1671/2021/hess-25-1671-2021.pdf)

## Research question

Which of LSTM, CNN and NARX better forecasts well groundwater levels from recent groundwater and meteorological information in a regional study?

## Principal contributions

Direct groundwater benchmark across architectures, one-step and sequence prediction, highlighting the importance of inputs and forecast mode.

## Mathematical foundations

A NARX map has the form $\hat h_t=f(h_{t-1:t-p},x_{t:t-q})$, with recursive evaluation substituting predicted heads for unavailable future observations. CNN and LSTM structures instead summarize windows with learned filters and recurrent state, respectively.

## Methodology

Use time-series meteorological and groundwater data and tune network configurations. Evaluate both recursive single-step model variants and sequence-to-sequence forecasts.

## Experimental design

Seventeen Upper Rhine wells, mainly shallow groundwater, with explicit time-based evaluation and persistence comparison. Performance varies substantially across sites and forecast approaches.

## Main results

The authors find useful results for all architectures. CNN and NARX on average perform best in key comparisons, while sequence-to-sequence training substantially improves CNN and LSTM relative to recursive application.

## Limitations and assumptions

Regional and well-specific results limit cross-aquifer claims. Exogenous driver availability, historical records and omitted pumping can affect performance. No general transfer experiment.

## Reproducibility

Availability section documents public groundwater records and model resources. Reconstruct exact weather/forecast input availability and use the published temporal split when reproducing. [Archived repository](https://doi.org/10.5281/zenodo.4018722)

## Relevance to groundwater and environmental modeling

Use as an application baseline and design a stronger spatial transfer benchmark above it. Track head change, threshold crossing and error by hydrogeological setting.

## Connections

[[kratzert2019]] suggests pooling across sites. [[nearing2024]] supplies an evaluation precedent for geographic holdout. MODFLOW 6 supplies a process-model comparator.

## Questions for independent study

When can persistence appear strong despite failing under drought or new pumping? Which observations would allow the model to separate recharge from abstraction?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]


## Phase 2 result qualification

In Fig. 4a, NARX generally leads on mean meteorology-only sequence-to-value metrics, with a small rBias advantage for CNNs. Figure 4b adds the prior week's observed head, changing the information set and making persistence the immediate comparison. In Fig. 7, NARX can have lower squared correlation despite better performance on other error measures. [Version of record, §§4.1–4.2](https://hess.copernicus.org/articles/25/1671/2021/)

<!-- local-pdf -->
Local copy · [PDF](../pdfs/hydrology/Wunsch_2021_GroundwaterForecasting.pdf) (version of record).
