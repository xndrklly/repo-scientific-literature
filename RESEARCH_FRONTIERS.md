# Research frontiers

Evidence snapshot · 2026-12-09. Discovery included recent OpenAlex results and Crossref queries. Interpret findings within the stated benchmarks and publication versions. See [[RESEARCH_LOG]] for search provenance.

## Demonstrated capabilities

| Capability | Evidence | Claim boundary |
|---|---|---|
| Efficient forward surrogates for simulated families | FNO benchmarks on Burgers, Darcy and Navier–Stokes. [[li2021]] | Learned support, geometry, boundary conditions, solver tolerance and grid frequency content matter. |
| Few-shot retargeting within numerical PDE benchmarks | Poseidon adapts a fluid-pretrained model to 15 downstream tasks, including nine unseen PDE tasks. [[herde2024]] | Evidence concerns performance after adaptation using task-specific examples and simulation ground truth. |
| Adaptation across geophysical forecast targets | ClimaX covers weather and climate benchmark tasks. Aurora covers weather, atmospheric composition, waves and cyclone tracks after adaptation. [[nguyen2023]] · [[bodnar2025]] | Test regimes and reference products differ by application. Weather forecast skill alone gives no evidence about long-horizon climate statistics. |
| Learned probabilistic forecasting | GenCast beats its operational comparator in CRPS on most reported 2019 targets. [[price2025]] | Distributional skill is tied to initialization, verification source, forecast vintage and scoring target. |
| Shared hydrologic prediction | CAMELS-based pooling improves runoff prediction in a regional study. Global held-out gauge results support river forecast transfer. [[kratzert2019]] · [[nearing2024]] | Basin splits and gauge coverage bound the evidence. Well forecasting requires its own split and outcomes. |
| Regional data-driven groundwater forecasting | Wunsch et al. compare nonlinear autoregression, CNNs and recurrent models over 17 Upper Rhine wells. [[wunsch2021]] | Direct groundwater evidence for that study region and its forecast designs. |

## Competing approaches and emerging evidence

| Approach | When to compare it | What would strengthen the claim |
|---|---|---|
| Task-specific simulator surrogate, FNO, DeepONet or mesh operator | Many repeated solves for consistent equations and observation geometry | Hold out forcing, conductivity contrasts, geometry and boundary scenarios separately. Verify grid convergence and evaluate gradients and budgets. |
| Broad transformer or state-space pretraining | Data-rich simulations with enough target overlap to support transfer | Same-backbone scratch and in-domain pretraining controls. Explicit data-overlap audit and family holdouts. Poseidon is the strongest detailed benchmark here. Soares et al. report results across The Well domains with spatial–spectral tokens and a state-space backbone. Manual replication and stronger independent comparisons are pending. [Soares et al.](https://arxiv.org/abs/2511.21861) |
| Physics-informed adaptation | Governing equations and boundary conditions are known and labeled solutions are scarce | Medvedev et al. report competitive fine-tuning with residuals and boundary conditions and hybrid gains under selected shifts on an unseen two-dimensional Poisson task. Test against alternative physical losses, conservative solvers and unseen forcing. [Medvedev et al.](https://arxiv.org/abs/2603.15431) |
| Pooled observation model or regional transfer | Historical measurements and drivers have more operational value than synthetic field coverage | Compare persistence, autoregression and pooled networks on aquifer-block plus temporal holdouts. Audit observation and forecast latency. [[wunsch2021]] |
| Hybrid solver–ML and posterior inference | Conservation, boundary handling or parameter uncertainty drive decisions | Compare learned closure or acceleration to the calibrated reference solver. Retain the option to re-evaluate uncertain cases using the solver. Measure posterior bias from surrogate error. [Stuart](https://doi.org/10.1017/S0962492910000061) |

A recent harmonised Earth dataset provides infrastructure for comparing data mixtures and harmonization choices. Shared preprocessing provides an opportunity to hold regridding, coordinate definitions and units fixed while varying model designs. The effect of this dataset on generalization requires measurement. [Harmonised dataset](https://doi.org/10.1038/s41597-026-07913-w)

## Open scientific problems

- **Transfer and extrapolation.** Quantify how gains depend on variation in coefficient laws, boundary conditions, geometry, sampling, dimensionality and process family. Require disjoint trajectories before forming temporal pairs. Use geographic and temporal blocks for field data. Test negative transfer from inappropriate simulation priors.
- **Long-horizon stability and climate fidelity.** Separate one-step accuracy, rollout skill, and long-run statistics. Measure autocorrelation, spectra, conservation, extremes, and response to controlled forcing shifts. Weather checkpoints need purpose-built evaluation for changing climate.
- **Data and compute.** Reanalysis and numerical ensembles inherit assimilation and simulator biases. Gauge and well observations have uneven coverage and access. Pumping and screened depths can be missing. Track raw data provenance, sample independence, license, processing, simulation solves, pretraining and fine-tuning compute, and inference cost.
- **Reliability.** Measure bias, proper scores, spread–skill, coverage and joint extremes by physical regime. Use blocked uncertainty intervals and report tail sample counts. Add physical diagnostics and failure cases. A well-calibrated marginal ensemble may still give wrong joint threshold probabilities.
- **Inverse identification.** Distinguish the likelihood, prior, numerical error and structural discrepancy. Test whether additional flux, pumping or tracer data improve identifiability. Validate posterior coverage on synthetic truth and posterior predictive behavior on held-out measurements.

## Groundwater research opportunities

### Ready for controlled testing

1. **Confined flow emulator.** Start from a documented MODFLOW 6 case or verified finite-volume solver. Generate independent input draws for conductivity $K$, specific storage $S_s$, recharge and pumping, geometry, initial head and boundaries. Solve $S_s\partial_t h=\nabla\cdot(K\nabla h)+q$ with sign-consistent volumetric source $q$. Here $S_s$ is specific storage in inverse length for a 3D confined formulation, $h$ is head, and $q$ is volume of water per bulk volume per time. For a depth-integrated 2D formulation substitute storativity and transmissivity and use consistent areal forcing. Compare standard solver, train-from-scratch FNO and pretrained adaptation. Verify global storage change against net integrated inflow and sources. [MODFLOW 6](https://doi.org/10.3133/tm6A55)
2. **Well forecasting with genuine spatial transfer.** Start from persistence, climatology, autoregression and a pooled dynamic model. Test an aquifer-block and forward-time split with predeployment metadata only. Report absolute head and changes, drought drawdown, event calibration, and skill by lead and hydrogeology. Existing work supports the feasibility of individual well forecasting. [[wunsch2021]]
3. **Surrogate-assisted inverse model.** Build a small synthetic experiment with sparse heads, then add flow observations. Compare posterior summaries with a reference solver and track both runtime and bias. Use simulated truth for coverage before considering field deployment. [Stuart](https://doi.org/10.1017/S0962492910000061)

### Hypotheses requiring new evidence

- Fluid-domain pretraining may reduce groundwater simulator data requirements when target geometry, boundary handling and physical regimes are compatible. Compare to scratch of identical architecture and in-domain low-fidelity pretraining before attributing gains to broad scope.
- Atmospheric foundation forecasts may improve recharge or head ensembles after temporal and spatial downscaling and coupling to local geology and abstraction. Compare to observed forcing and ordinary NWP under equal information latency.
- A shared groundwater representation may support head forecasts, aquifer parameter inversion and river–aquifer exchange across basins. Demonstration would require independent multi-task data with enough geometry, pumping, flux and hydrostratigraphic information, calibrated predictions, and robust held-out aquifer validation.

Candidate Phase 2 inputs include USGS groundwater levels and independently available weather drivers. Inspect timestamp, pumping metadata, screened intervals, time zone, and completeness before defining observational coverage. The public MODFLOW 6 implementation can serve as a reproducible synthetic reference. [USGS groundwater levels](https://waterdata.usgs.gov/nwis/gw) · [MODFLOW 6](https://github.com/MODFLOW-ORG/modflow6)

The recent groundwater PINN review is a secondary source for screening field-validation studies. Trace any claimed field performance back to the primary dataset and experiment. [Ma et al.](https://doi.org/10.1007/s12665-026-12866-9)

## Minimum transfer report

Specify exact overlap across pretraining and downstream partitions, units and grids, initialization, adaptation budget, independent sample count, uncertainty, solver accuracy, runtime and baseline parity. Report improvement by regime and negative results. Use physically meaningful endpoints alongside head RMSE, including boundary flux, budget closure, threshold timing and predictive calibration.
