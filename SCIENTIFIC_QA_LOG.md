# Scientific quality assurance log

## 2026-12-10

| Record | Evidence independently inspected | Finding and disposition |
|---|---|---|
| `lu2021` | [arXiv v3 title page](https://arxiv.org/pdf/1910.03193v3) | The precursor has a different title and three authors. The five-author journal citation is a distinct version of the same research line. A v3 file must be identified separately and numerical results from it cannot verify the final article. Added an explicit provenance note. |
| `li2021` | [ICLR manuscript, §5 and tables](https://arxiv.org/pdf/2010.08895) | Keep the zero-shot spatial-temporal super-resolution claim tied to the reported Navier–Stokes test. The Darcy comparison uses a steady elliptic equation. A Darcy head metric does not establish flux or conservation accuracy. |
| `herde2024` | [arXiv v2 record](https://arxiv.org/abs/2405.19101) | The record supports 15 downstream tasks and describes semigroup-based training. This is adapted transfer. The detailed ranking and sample gains require Table 1 and Supplement D. |
| `wunsch2021` | [Final article §§3, 4.1–4.2, Figs. 4 and 7](https://hess.copernicus.org/articles/25/1671/2021/) | Verified 17 wells and weekly time steps. The meteorology-only sequence-to-value average generally favors NARX, with an rBias exception. Lagged head improves one-step results but changes the information set. For sequence-to-sequence results NARX can have lower squared correlation despite lower error on other metrics. Added the comparator and metric qualifications. |
| `lu2022fair` | [Publisher record and §5 overview](https://www.sciencedirect.com/science/article/pii/S0045782522001207), [DOE manuscript](https://www.osti.gov/servlets/purl/1976975) | Added the 2022 version of record, volume 393, article 114778. The authors compare 16 benchmarks. Use the study to examine architecture adaptations and noise sensitivity. Any universal model ranking would exceed this evidence. |

The manifest records file verification. The table records claim-level checks and specifies the sources inspected. The existing Phase 1 note evidence statements record the original assessment depth. Pending independently audited items include the remaining reported metrics, theoretical assumptions and bibliography fields where this log does not record a primary-source comparison.


### Local full-text checks

| Record | Location in source | Result |
|---|---|---|
| `raissi2019` | Journal pp. 686–707, §§2.1–2.2, Fig. 1 and Appendix A | The acquired PDF has the journal title page and last printed page. In the continuous-time construction the residual is evaluated at collocation points and its squared loss is combined with the observed initial/boundary loss. The reported relative $L^2$ error of $1.97\times10^{-3}$ applies to the illustrated Schrödinger test. It gives no guarantee about unsampled residuals or other PDEs. |
| `li2021` | §5.4, Fig. 1 and Appendix A.4 | Verified the $64\times64\times20$ to $256\times256\times80$ Navier–Stokes example at viscosity $10^{-4}$. Darcy relative errors in the resolution table are field errors. They do not measure conservation or boundary flux. |
| `herde2024` | §3, Eq. 11, Table 1, Supplement Tables 8–9 and §4 | Efficiency gain matches a specified scratch-model error and varies with baseline sample count and model size. The Results text gives a median 20 Poseidon-L samples against FNO trained with 1,024. This is about a 50-fold comparison under that definition. The 14/15 overall ranking is from the authors' discussion of the selected downstream tasks. It is distinct from the unseen-PDE subset ranking and excludes the cost of pretraining from the sample-gain ratio. |
| `stuart2010` | §4, Eq. 4.1 and Theorems 4.1, 4.2, 4.6 | For additive independent Gaussian noise the likelihood potential is half the squared covariance-whitened residual. The Hellinger stability result assumes the stated lower-bound, continuity and Gaussian integrability conditions. Posterior approximation controls changes in the potential under its own hypotheses. A held-out average state error is insufficient to apply the theorem. |
| `price2025` | Fig. 2 and associated results | The 97.2% result is a fraction of 1,320 variable/lead/level combinations with statistically significant CRPS improvements against the paper's ENS comparator. It does not count distinct weather events. |
| `mccabe2023` | [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/d7cb9db5ade2db7814fbd01ee59f4c7b-Abstract.html) and title page | Corrected the old preprint-only record to the NeurIPS 2024 publication, *Multiple Physics Pretraining for Spatiotemporal Surrogate Models*. The legacy citation key remains stable and retains arXiv:2310.02994 as a related identifier. |
| `herde2024` author metadata | [Proceedings record](https://proceedings.nips.cc/paper_files/paper/2024/hash/84e1b1ec17bb11c57234e96433022a9a-Abstract-Conference.html) and archived title page | The automated Crossref surname-order comparison flagged this record. The author order and spellings in the proceedings and arXiv v2 agree with the bibliography. |
| `lu2021` journal version | [Publisher record](https://www.nature.com/articles/s42256-021-00302-5) and [faculty course PDF](https://aiichironakano.github.io/cs653/Lu-DeepONet-NMachineIntell21.pdf) | The acquired version carries the five authors and the final article title. The historical detailed note still distinguishes the precursor results that were actually assessed. |
| `hersbach2020` | [Publisher full text](https://rmets.onlinelibrary.wiley.com/doi/full/10.1002/qj.3803) | The article's reanalysis evaluation focuses on the product coverage at publication. Keep the study period distinct from subsequent operational extensions. The publisher HTML can support review independently of local PDF acquisition. |

The [Crossref audit](workflow/crossref-audit-2026-12-10.json) contains 30 DOI lookups from the first pass, with 19 responses and 11 HTTP 429 responses. Crossref rate-limited that batch. The McCabe proceedings update was verified separately against the proceedings. The rows above supersede the limited evidence descriptions only for the specific checks stated.


### Further checks of the priority notes

| Record | Checked location | Finding |
|---|---|---|
| `vaswani2017` | Archived proceedings, Table 2 and §6.1, plus [arXiv v7](https://arxiv.org/pdf/1706.03762v7) | English–German is 28.4 BLEU in both copies. Proceedings Table 2 and its prose give English–French as 41.0. The arXiv v7 abstract and Table 2 give 41.8 while its prose retains 41.0. Revised the note to record the discrepancy. |
| `he2022` | Proceedings Table 3 | Confirmed 87.8% ImageNet-1K accuracy for ViT-H with 448-pixel fine-tuning using ImageNet-1K data. |
| `bodnar2025` | Fig. 5a and results | Confirmed roughly 92% of evaluated target-variable, pressure-level and lead-time combinations had lower RMSE than IFS HRES in the 0.1-degree comparison. Pressure coverage follows the study's analysis availability. |
| `kratzert2019` | §3.2 | Confirmed median NSE 0.74 for the EA-LSTM ensemble and 0.53 for mHM in the comparable basin evaluation. The aggregate difference does not imply a gain at every basin. |
| `nearing2024` | Abstract and results on forecast lead | The paper compares up to five-day extreme-event forecast reliability with GloFAS zero-lead nowcasts for the studied river setting. The comparator's horizon matters to the claim. |
| `nguyen2023` | §2.3 and Fig. 4 | Verified the article reports ClimateBench performance and evaluates the IFS comparison at 1.40625 degrees on ERA5. Operational comparisons at other grids require their own evidence. |
| `kovachki2023` | §§4 and 9, Theorems 8 and 11–14 | Discretization invariance of the construction and approximation by the function-space architecture concern different errors. The theorems do not bound the generalization error of a particular trained model. |
| `bommasani2021` | §1.1 | Verified the note's summary that common pretrained models can propagate defects downstream. The report frames this as a systemic risk rather than a measured cross-domain effect size. |
| `lu2021` | Journal architecture text and results discussion | Confirmed the common input sensor locations in the stated setup and the factor study involving number of sensors, training data, network size and optimizer. Keep the final article's experiments distinct from precursor examples. |

These are targeted checks across the 15 detailed notes. Reproduction of experiments, independent proof checking of all theorems, ancillary supplement verification, and exhaustive claim review of the other indexed works remain open. The manifest's structural completeness checks are separate from those tasks.
