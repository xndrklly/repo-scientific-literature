---
citekey: raissi2019
year: 2019
tags:
  - paper-note
  - physics
---

# Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations

## Bibliographic record

Raissi, M.; Perdikaris, P.; Karniadakis, G.E. (2019). **Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations**. Journal of Computational Physics 378, 686–707. [Primary record](https://doi.org/10.1016/j.jcp.2018.10.045)

## Evidence basis

Limited for the version of record. Full primary precursor manuscripts Part I (1711.10561) and Part II (1711.10566) plus Crossref journal metadata. Journal-specific tables were not checked. [Source assessed](https://arxiv.org/abs/1711.10561)

[Part II precursor](https://arxiv.org/abs/1711.10566)

## Research question

Can a differentiable model fit sparse observations while satisfying nonlinear PDEs, and can the same construction identify unknown PDE parameters?

## Principal contributions

Combines data or boundary losses with PDE residuals and distinguishes continuous-time collocation from discrete-time Runge–Kutta constructions.

## Mathematical foundations

Represent $u_\theta(t,x)$ and compute $r_{\theta,\lambda}=\partial_t u_\theta+\mathcal N[u_\theta;\lambda]$ with automatic differentiation. Fit $\theta$ and, for discovery, $\lambda$ by minimizing data mismatch and sampled residuals. Implicit Runge–Kutta constrains learned stage values in the discrete-time form.

## Methodology

Use dense neural networks with PDE derivatives obtained from their differentiable representation. Train against measurements and prescribed constraints or discrete snapshots.

## Experimental design

Synthetic benchmarks include Burgers forward problems in Part I and parameter discovery for equations including Burgers and Navier–Stokes in Part II. Experiments vary observations and noise in selected settings.

## Main results

Precursors show forward approximations and coefficient recovery on selected problems given appropriate governing templates and sufficient informative data. Evidence is numerical.

## Limitations and assumptions

Loss terms need consistent scales. Collocation and optimization can miss fronts, stiff dynamics, flux discontinuities and non-identifiability. Parameters are inferred only within the assumed hypothesis class.

## Reproducibility

The two linked precursor papers expose model setup, losses and numerical examples. Pin collocation, data generation, optimizer and initialization. Joint comparison to the journal text remains open.

## Relevance to groundwater and environmental modeling

Apply a Darcy residual with flux and boundary terms, but compare against finite-volume or finite-difference budgets. Jointly inferred conductivity and recharge can compensate for each other.

## Connections

[[lu2021]] and [[li2021]] amortize solution across inputs. PINO in [[LITERATURE_INDEX]] adds residual losses to a learned operator. Stuart provides a posterior-based alternative to point identification.

## Questions for independent study

Nondimensionalize a head PDE. What parameter combinations can be identified from sparse heads under constant recharge? How do flux observations change that?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]


## Phase 2 journal check

The local journal copy spans printed pp. 686–707. The original note's evidence statement identifies the precursor manuscripts used for that assessment. The Phase 2 check verifies the continuous-time residual setup and the Fig. 1 Schrödinger comparison in the final article. The reported relative error applies to the illustrated test. See [[SCIENTIFIC_QA_LOG]].

<!-- local-pdf -->
Local copy · [PDF](../pdfs/scientific-ml/Raissi_2019_PhysicsInformedNeuralNetworks.pdf) (institution-hosted version of record).
