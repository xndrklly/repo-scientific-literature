---
citekey: herde2024
year: 2024
tags:
  - paper-note
  - scientific-foundation
---

# Poseidon: Efficient Foundation Models for PDEs

## Bibliographic record

Herde, Maximilian; Raonić, Bogdan; Rohner, Tobias; Käppeli, Roger; Molinaro, Roberto; de Bézenac, Emmanuel; Mishra, Siddhartha (2024). **Poseidon: Efficient Foundation Models for PDEs**. Advances in Neural Information Processing Systems 37, 72525–72624. [Primary record](https://doi.org/10.52202/079017-2311)

## Evidence basis

Full text, arXiv:2405.19101 v2, main results Table 1 and Supplement D. [Source assessed](https://arxiv.org/pdf/2405.19101v2)

## Research question

Does pretraining a shared operator backbone on simulated fluid dynamics reduce downstream data requirements, including unseen PDE classes?

## Principal contributions

Poseidon combines a multiscale operator transformer, time-conditioned normalization, and training on all valid temporal pairs under autonomous evolution.

## Mathematical foundations

For autonomous dynamics, $u(t_j)=\mathcal S_{t_j-t_i}(u(t_i))$. Pair enumeration grows as $O(T^2)$ per $T$-frame trajectory, while pairs share information. Condition normalization on elapsed time. Use relative error at a given sample budget or compare samples at matched error.

## Methodology

Pretrain on simulated fluid trajectories. Fine-tune task-specific components and model weights for downstream initial-state or solution operators. Include scratch and pretrained comparators.

## Experimental design

Fifteen downstream tasks and sample-efficiency curves. Nine tasks use PDEs absent from pretraining. Tables compare multiple capacity scales and scratch FNO, CNO and operator-transformer baselines.

## Main results

Reports best performance on eight of nine unseen-PDE tasks, including the unseen time-dependent tasks. Gains depend on comparator, task and sample budget; the paper describes a median sample gain of about an order of magnitude over scratch CNO/scOT.

## Limitations and assumptions

New physics receives downstream training data. Simulation families, dimensions and parameter regimes bound generalization evidence. Correlated temporal pairs remain within the same trajectory split.

## Reproducibility

Authors provide code, data and checkpoints. Re-run evaluation by task with published splits, seeds and fine-tuning budgets. Include pretraining cost separately and use a same-backbone scratch control. [Code](https://github.com/camlab-ethz/poseidon) · [Checkpoints and datasets](https://huggingface.co/camlab-ethz)

## Relevance to groundwater and environmental modeling

Test whether a fluid-pretrained backbone gives a meaningful gain on Darcy or transient confined aquifer flow under low simulation budgets.

## Connections

[[li2021]] and [[kovachki2023]] define operator baselines. Multiple Physics Pretraining and The Well provide related transfer and benchmark infrastructure.

## Questions for independent study

Which gain survives same-backbone and matched-compute controls? How would you redesign temporal training for nonstationary pumping and recharge?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]


## Phase 2 baseline qualification

The Results text reports a median 20 adapted Poseidon-L samples to match FNO with 1,024 training samples. This comparison is specific to the chosen scratch FNO references and excludes pretraining data from the adaptation count. Table 1 defines different reference counts for time-dependent and time-independent tasks. See [[SCIENTIFIC_QA_LOG]].

<!-- local-pdf -->
Local copy · [PDF](../pdfs/foundation-models/Herde_2024_Poseidon.pdf) (arXiv v2).
