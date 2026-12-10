---
citekey: price2025
year: 2025
tags:
  - paper-note
  - uncertainty
---

# Probabilistic weather forecasting with machine learning

## Bibliographic record

Price, Ilan; Sanchez-Gonzalez, Alvaro; Alet, Ferran; Andersson, Tom R.; El-Kadi, Andrew; Masters, Dominic; Ewalds, Timo; Stott, Jacklynn; Mohamed, Shakir; Battaglia, Peter; Lam, Remi; Willson, Matthew (2025). **Probabilistic weather forecasting with machine learning**. Nature 637(8044), 84–90. [Primary record](https://doi.org/10.1038/s41586-024-08252-9)

## Evidence basis

Full text, Nature version of record, Methods and Figs. 1–4. [Source assessed](https://www.nature.com/articles/s41586-024-08252-9.pdf)

## Research question

Can learned ensembles provide skillful and physically coherent medium-range weather scenarios?

## Principal contributions

GenCast uses conditional diffusion to sample multiple plausible future weather fields with sequential rollout.

## Mathematical foundations

A conditional denoiser learns to recover the next-state residual from corrupted samples given recent atmospheric states. Independent draws propagated autoregressively form an ensemble. $\mathrm{CRPS}(F,y)=\mathbb E|X-y|-\frac12\mathbb E|X-X'|$ scores marginal distributions with independent $X,X'\sim F$.

## Methodology

Train on ERA5 and sample forecast trajectories from perturbed initial conditions and conditional noise. Evaluate ensembles over lead times and individual fields and events.

## Experimental design

Compare to ECMWF ENS during the 2019 test period on 1,320 variable, level and lead-time targets. Assess ensemble calibration, extreme events, tropical cyclone tracks and wind power.

## Main results

The paper reports greater CRPS skill on 97.2% of the 1,320 reported targets, under its benchmark conditions. This proportion summarizes targets and does not count independent weather events.

## Limitations and assumptions

Marginal CRPS alone misses joint forecast consistency. The comparator and initializing analyses reflect vintage; finite ensemble size affects tails. Reanalysis is a proxy for atmospheric truth.

## Reproducibility

Data and code availability describe public ERA5 and model resources. Operational ENS and initial analysis parity matter. Fix forecast start dates, ensemble size and observational reference. [Code and weight links](https://github.com/google-deepmind/graphcast)

## Relevance to groundwater and environmental modeling

Groundwater ensembles could propagate recharge and pumping uncertainty. Calibration must be stratified by site, stress event and lead time and tested against simple statistical ensembles.

## Connections

[[bodnar2025]] addresses adaptation and deterministic forecasts. Gneiting and Raftery justify proper scores. Stuart distinguishes prediction from inverse posterior inference.

## Questions for independent study

Derive the empirical ensemble CRPS. How could two equally calibrated well-wise forecasts imply different probabilities of regional threshold failure?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/uncertainty/Price_2025_GenCast.pdf) (publisher copy).
