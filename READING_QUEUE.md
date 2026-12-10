# Reading queue

The baseline notes are ready. Each item remains unread from the reader’s perspective until you record your own completion. Start with the listed prerequisites and use the companion readings in [[LEARNING_ROADMAP]].

| Order | Paper | Difficulty | Prerequisites | First-pass task | Status |
|---:|---|---|---|---|---|
| 1 | [[bommasani2021|Bommasani et al. (2021)]] | Intermediate | Probability and basic ML training | Identify the minimum evidence for calling a model reusable. | Queued |
| 2 | [[vaswani2017|Vaswani et al. (2017)]] | Intermediate | Matrix products, softmax and cross-entropy | Derive attention scaling and memory cost. | Queued |
| 3 | [[he2022|He et al. (2022)]] | Intermediate | ViT tokens and reconstruction losses | Propose masking schemes for well records. | Queued |
| 4 | [[lu2021|Lu et al. (2021)]] | Intermediate | Function sampling, low-rank expansions and compactness | Separate input sensor and output query effects. | Queued |
| 5 | [[li2021|Li et al. (2021)]] | Advanced | FFT and basic PDE discretization | Derive the Fourier layer and define Darcy transfer tests. | Queued |
| 6 | [[kovachki2023|Kovachki et al. (2023)]] | Advanced | Function spaces, integral kernels and quadrature | Work through discretization convergence and approximation assumptions. | Queued |
| 7 | [[raissi2019|Raissi et al. (2019)]] | Advanced | Boundary conditions, autodifferentiation and optimization | Construct a dimensionally consistent Darcy residual. | Queued |
| 8 | [[herde2024|Herde et al. (2024)]] | Advanced | Time evolution, operator learning and attention | Audit how downstream sample efficiency was measured. | Queued |
| 9 | [[nguyen2023|Nguyen et al. (2023)]] | Intermediate | Reanalysis, CMIP ensembles and attention | Trace variable aggregation and the evaluation regimes. | Queued |
| 10 | [[bodnar2025|Bodnar et al. (2025)]] | Advanced | ClimaX, forecast benchmarking and rollout | Compare adaptation costs and available baselines across tasks. | Queued |
| 11 | [[kratzert2019|Kratzert et al. (2019)]] | Intermediate | LSTM, catchment attributes and NSE | Identify what static features can encode and how to test this. | Queued |
| 12 | [[nearing2024|Nearing et al. (2024)]] | Intermediate | Basin splitting and event thresholds | Design a stricter geographic holdout for groundwater. | Queued |
| 13 | [[wunsch2021|Wunsch et al. (2021)]] | Intermediate | Autoregression and groundwater head observations | Specify persistence, hindcast and temporal generalization controls. | Queued |
| 14 | [[stuart2010|Stuart (2010)]] | Advanced | Measure-based Bayes, elliptic PDEs and Gaussian priors | Derive a linear–Gaussian posterior and test forward-model bias. | Queued |
| 15 | [[price2025|Price et al. (2025)]] | Advanced | Conditional generative models, proper scores and uncertainty | Compute CRPS and plan an ensemble calibration audit. | Queued |

After the priority queue, read Chen and Chen and Lanthaler for proofs, Gneiting and Raftery for forecast evaluation, and the MODFLOW reference before implementing the groundwater benchmark. Use the index for source links.


## Five readings for immediate study

1. [[kovachki2023]] · Work through the operator construction and distinguish approximation, discretization convergence and trained-model error.
2. [[li2021]] · Re-derive the spectral layer, then separate fixed-grid Darcy metrics from spatiotemporal super-resolution evidence.
3. [[herde2024]] · Read Table 1 and Supplement D. Trace the definition of sample gain and identify which scratch comparisons match architecture and adaptation data.
4. [[wunsch2021]] · Compare Figs. 4 and 7. Write down the observation latency, persistence benchmark and independence assumptions for a realistic well forecast.
5. [[stuart2010]] · Derive a linear–Gaussian posterior, then identify the likelihood terms perturbed by biased surrogate heads.
