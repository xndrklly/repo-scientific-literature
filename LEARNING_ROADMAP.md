# Learning roadmap

Difficulty is estimated for a first reading: **Introductory** assumes undergraduate probability, calculus and linear algebra. **Intermediate** adds ML optimization, basic PDEs or domain statistics. **Advanced** adds functional analysis, numerical PDEs or Bayesian inference. Use [[READING_QUEUE]] for the order of detailed notes.

| Order | Reading block | Prerequisites | Output to check understanding |
|---|---|---|---|
| 1 | **Essential mathematical and conceptual foundations.** Cooley and Tukey for FFT, Hinton and Salakhutdinov or LeCun et al. for representations, Pan and Yang for transfer terminology. Then [[vaswani2017]]. | Matrix calculus, complex numbers, DFT, probabilities, gradient descent. Introductory–intermediate. | Derive one attention layer and a discrete convolution via Fourier multiplication. Write two precise examples of task and domain shift. |
| 2 | **Core foundation model literature.** [[bommasani2021]] introduction, then BERT, SimCLR and [[he2022]]. Read GPT-3 for in-context learning and Hoffmann et al. for compute/data tradeoffs. | Stage 1, cross-entropy, embeddings and train/test protocols. Intermediate. | Compare masked reconstruction, next-token prediction, contrastive learning and adaptation. Specify which targets are derived from data in each case. |
| 3 | **Core neural operator literature.** Chen and Chen theorem statement, [[lu2021]], [[li2021]], then [[kovachki2023]] §§2–3 and proofs on second reading. Read Lanthaler et al. after learning compactness and function-space norms. | DFT, elliptic PDEs, boundary conditions, numerical grids, Banach and Hilbert spaces. Intermediate for designs, advanced for theorems. | Derive DeepONet and FNO from finite-rank and integral representations. Compare resolution transfer against reference convergence. |
| 4 | **Scientific foundation model applications.** Karniadakis review, [[raissi2019]], PINO, PDEBench, then [[herde2024]]. In parallel read ERA5, [[nguyen2023]], GraphCast and [[bodnar2025]]. Finally CAMELS, [[kratzert2019]], [[nearing2024]], MODFLOW 6 and [[wunsch2021]]. | Operator basics, PDE residuals, time integration, runoff and groundwater balance, reanalysis and domain shift. Intermediate–advanced. | Diagram the evaluation units and held-out sets of Poseidon, Aurora and the ungauged flood study. Explain which transfer claims each can support. |
| 5 | **Advanced and emerging research.** Gneiting and Raftery before [[price2025]]. Read Stuart alongside a low-dimensional Bayesian inverse exercise. Continue with The Well, Multiple Physics Pretraining, multioperator extrapolation, physics-informed fine-tuning and the latest groundwater review. | Proper scoring rules, time dependence, Bayesian inverse theory, numerical error and uncertainty propagation. Advanced. | Compute empirical CRPS and derive a Gaussian inverse posterior. Write an aquifer experiment comparing scratch, in-domain pretraining and cross-domain pretraining. |

## Mathematical self-checks

- **Before operators:** explain the relationship between point samples, discretized vectors and the continuous field. Compare $L^2$ state error and $H^1$ gradient error for a high-frequency sinusoid.
- **Before physics-informed training:** derive boundary and source terms from mass conservation. Check dimensions and boundary signs. Interpret why residual and data loss weights affect optimization.
- **Before foundation model comparisons:** distinguish zero-shot, few-shot, fine-tuning and in-context inference. Identify the independent experimental unit in a simulation corpus and in a gauge dataset.
- **Before inverse problems and ensembles:** distinguish prior, likelihood, posterior and posterior predictive distribution. Check conditioning against identifiability, then score a forecast ensemble with CRPS and assess coverage by regime.

For paper citations and companion readings, use [[LITERATURE_INDEX]]. Record first-pass questions and prerequisite gaps in [[RESEARCH_LOG]].
