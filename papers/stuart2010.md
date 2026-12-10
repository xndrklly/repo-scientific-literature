---
citekey: stuart2010
year: 2010
tags:
  - paper-note
  - inverse
---

# Inverse problems: A Bayesian perspective

## Bibliographic record

Stuart, A. M. (2010). **Inverse problems: A Bayesian perspective**. Acta Numerica 19, 451–559. [Primary record](https://doi.org/10.1017/S0962492910000061)

## Evidence basis

Full text, version of record via Caltech repository copy, §§2–5, especially §3.3 on subsurface geophysics and §4 on well-posedness and approximation. [Source assessed](https://authors.library.caltech.edu/71949/1/stuart15c.pdf)

## Research question

How can ill-posed inverse problems be formulated in function space so that uncertainty, stability and numerical approximation can be analyzed?

## Principal contributions

Defines inverse problems in terms of prior and posterior measures, gives common well-posedness and approximation conditions, and surveys sampling, filtering and variational algorithms.

## Mathematical foundations

Given prior $\mu_0$, data $y$ and potential $\Phi(u;y)$, the posterior satisfies $d\mu^y/d\mu_0=Z(y)^{-1}\exp[-\Phi(u;y)]$. For independent Gaussian noise with covariance $\Gamma$, $\Phi=\tfrac12\|\Gamma^{-1/2}(y-\mathcal G(u))\|^2$. Hellinger distance measures posterior stability and approximation under stated integrability and regularity assumptions.

## Methodology

Specify the prior and data observation map on compatible spaces, derive the likelihood under a noise model, and analyze well-posedness before discretization. Discuss the role of MCMC, particle methods, filters and optimization in approximating different posterior quantities.

## Experimental design

The article is a mathematical review with worked examples, including heat equation inversion, fluid dynamics and elliptic subsurface flow with unknown permeability. Its principal evidence consists of theorems and examples.

## Main results

Establishes continuity of the posterior with respect to data in Hellinger distance under assumptions. Shows how controlled forward approximations can yield controlled posterior approximations. Applies a common conceptual framework to multiple inverse problems.

## Limitations and assumptions

Numerical posterior reliability depends on consistency of the prior, likelihood, observation and forward operator. Sparse measurements may leave the posterior highly prior-sensitive. A uniform held-out RMSE for a surrogate does not establish adequate posterior-weighted forward accuracy.

## Reproducibility

The version of record supplies proofs and model examples. Reproduce a linear–Gaussian case analytically, then use the elliptic example as a reference specification and compare discretizations and sampler convergence.

## Relevance to groundwater and environmental modeling

Direct mathematical basis for conductivity inversion from head observations, uncertainty in parameters and predictive uncertainty in future responses. Surrogate-assisted inversion should check posterior shift relative to the original solver.

## Connections

[[raissi2019]] illustrates point parameter estimation through residuals. [[li2021]] offers a forward map that can be inserted into a likelihood. [[price2025]] assesses conditional uncertainty in future states.

## Questions for independent study

Derive the Gaussian posterior for $y=Au+\eta$. Which directions remain prior-dominated as noise shrinks? Compare the exact and surrogate posteriors after adding a systematic forward bias.

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/uncertainty/Stuart_2010_BayesianInverseProblems.pdf) (repository version of record).
