---
citekey: kovachki2023
year: 2023
tags:
  - paper-note
  - operators
---

# Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs

## Bibliographic record

Kovachki, Nikola; Li, Zongyi; Liu, Burigede; Azizzadenesheli, Kamyar; Bhattacharya, Kaushik; Stuart, Andrew; Anandkumar, Anima (2023). **Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs**. Journal of Machine Learning Research 24(89), 1–97. [Primary record](https://www.jmlr.org/papers/v24/21-1524.html)

## Evidence basis

Full text, version of record, JMLR 24(89), 1–97. Focus on operator construction, approximation theorems and experiments. [Source assessed](https://www.jmlr.org/papers/volume24/21-1524/21-1524.pdf)

## Research question

How can neural networks learn maps between infinite-dimensional function spaces with common parameters across discretizations?

## Principal contributions

Unifies architecture, discretization sharing, approximation theory and graph, low-rank, multiscale and Fourier parameterizations.

## Mathematical foundations

An integral layer maps $v$ through $(\mathcal Kv)(x)=\int_D\kappa(x,y)v(y)\,dy$ plus a local linear term and nonlinear activation. Parameter sharing and convergence as a mesh is refined are stronger requirements than accepting another array size. Approximation uses continuity and compact subsets with specified norms.

## Methodology

Learn a composition of lifting, integral mixing, pointwise nonlinearities and projection. Discretize integral terms with quadrature or structured transforms.

## Experimental design

Theory plus differential-equation benchmark experiments, including Darcy and Navier–Stokes and multiple discretization resolutions.

## Main results

Establishes universal approximation of continuous operators under the paper’s assumptions and illustrates practical tradeoffs among parameterizations. Numerical resolution transfer supports the construction in specific cases.

## Limitations and assumptions

Approximation existence supplies neither sample complexity nor optimization guarantees. Error depends on approximation, input information, numerical discretization and training distribution.

## Reproducibility

JMLR article provides proofs, architectural details and code pointers. Check graph quadrature and use the same physical samples across resolutions to isolate grid error.

## Relevance to groundwater and environmental modeling

Provides the language to formulate conductivity-to-head and recharge-to-discharge maps and specify physically meaningful input and output norms.

## Connections

Extends [[li2021]] and relates to [[lu2021]]. Lanthaler et al. provide complementary encoder, approximation and reconstruction error analysis.

## Questions for independent study

Write conditions on which a discrete map converges to its continuum counterpart. When should errors be measured in $H^1$ instead of $L^2$?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/operators/Kovachki_2023_NeuralOperator.pdf) (version of record).
