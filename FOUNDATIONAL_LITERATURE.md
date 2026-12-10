# Foundational literature

The 15 priority reviews develop a common line of inquiry from representations and adaptation to function-space learning, physical constraints, forecast verification and groundwater. Each note states its evidence basis and includes study questions. [[LITERATURE_INDEX]] lists the wider source set.

## Priority assessments

| Paper | Why it is included | Evidence basis |
|---|---|---|
| [[bommasani2021|Bommasani et al. (2021)]] | Definition, adaptation modes and systemic evaluation concerns. | Full-text report, arXiv:2108.07258 v3, introduction and relevant adaptation, evaluation and systems sections. |
| [[vaswani2017|Vaswani et al. (2017)]] | Scaled dot-product and multi-head attention, masking and sequence modeling. | Full text, arXiv:1706.03762 v7, §§3–6 and Tables 1–3. |
| [[he2022|He et al. (2022)]] | High-mask reconstruction with a compute-efficient asymmetric encoder. | Full text, arXiv:2111.06377 and CVPR record, §§3–4 and ablation tables. |
| [[lu2021|Lu et al. (2021)]] | Branch–trunk approximation with flexible output queries. | Limited for the version of record. Full precursor arXiv:1910.03193 v3 and final publisher abstract/metadata. Experiments below refer to the precursor unless specified. |
| [[li2021|Li et al. (2021)]] | FFT-based operator layers with Darcy and resolution-transfer benchmarks. | Full text, arXiv:2010.08895 ICLR manuscript, §§3–5 and analysis appendices. |
| [[kovachki2023|Kovachki et al. (2023)]] | Function-space operator construction, convergence and approximation theory. | Full text, version of record, JMLR 24(89), 1–97. Focus on operator construction, approximation theorems and experiments. |
| [[raissi2019|Raissi et al. (2019)]] | Residual-based neural forward solution and parameter discovery. | Limited for the version of record. Full primary precursor manuscripts Part I (1711.10561) and Part II (1711.10566) plus Crossref journal metadata. Journal-specific tables were not checked. |
| [[herde2024|Herde et al. (2024)]] | Few-shot adapted operator transfer to new simulated PDE tasks. | Full text, arXiv:2405.19101 v2, main results Table 1 and Supplement D. |
| [[nguyen2023|Nguyen et al. (2023)]] | Variable-aware Earth system transfer across prediction and projection tasks. | Full text, arXiv:2301.10343 v5, §§4–6 and appendices, with ICML record. |
| [[bodnar2025|Bodnar et al. (2025)]] | Diverse geophysical pretraining and downstream model specialization. | Full text, Nature version of record, Methods and main task-specific comparisons. |
| [[kratzert2019|Kratzert et al. (2019)]] | Shared catchment learning and static attribute conditioning. | Full text, version of record, §§2–4 and results tables. |
| [[nearing2024|Nearing et al. (2024)]] | Held-out gauge evaluation and event-scale forecast skill. | Full text, Nature version of record, Methods, extended data and availability statements. |
| [[wunsch2021|Wunsch et al. (2021)]] | Direct well-level forecasting benchmark with classical neural architectures. | Full text, HESS version of record, §§2–5 and availability statement. |
| [[stuart2010|Stuart (2010)]] | Function-space Bayesian inference and inverse well-posedness. | Full text, version of record via Caltech repository copy, §§2–5, especially §3.3 on subsurface geophysics and §4 on well-posedness and approximation. |
| [[price2025|Price et al. (2025)]] | Conditional diffusion ensembles and probabilistic verification. | Full text, Nature version of record, Methods and Figs. 1–4. |

## Cross-paper comparisons

- **Approximation vs. transfer.** DeepONet and neural operator theory characterize maps and their approximation. Poseidon studies the empirical benefit of shared initialization under task-specific adaptation.
- **Constraint placement.** Compare PINN residuals on individual solutions with PINO residuals on operators and conventional discretizations with built-in conservation.
- **Earth forecasting vs. reuse.** Use GraphCast as a specialized deterministic baseline, Aurora as a task-adapted system and GenCast for probabilistic evaluation.
- **Hydrologic scale.** Compare basin pooling and ungauged evaluation with local well forecasting. Separate transfer between sites from forecast skill at sites seen in training.

For additional theory, read Cooley–Tukey, Chen and Chen, Lanthaler et al., Gneiting–Raftery and Stuart from [[LITERATURE_INDEX]].
