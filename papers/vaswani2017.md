---
citekey: vaswani2017
year: 2017
tags:
  - paper-note
  - attention
---

# Attention Is All You Need

## Bibliographic record

Vaswani, Ashish; Shazeer, Noam; Parmar, Niki; Uszkoreit, Jakob; Jones, Llion; Gomez, Aidan N.; Kaiser, Lukasz; Polosukhin, Illia (2017). **Attention Is All You Need**. Advances in Neural Information Processing Systems 30. [Primary record](https://papers.nips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)

## Evidence basis

Full text, arXiv:1706.03762 v7, §§3–6 and Tables 1–3. [Source assessed](https://arxiv.org/pdf/1706.03762v7)

## Research question

Can attention alone handle translation with better parallelism and quality than recurrent or convolutional sequence transduction?

## Principal contributions

Multi-head self-attention, encoder–decoder cross-attention, causal masking and positional encodings compose a single architecture for sequence transduction.

## Mathematical foundations

$\mathrm{Attn}(Q,K,V)=\mathrm{softmax}(QK^\top/\sqrt{d_k})V$. With independent unit-variance components, query–key dot-product variance scales with $d_k$. Multiple heads learn separate projections. Full attention mixes all tokens in one layer with quadratic sequence-length cost.

## Methodology

Train an encoder–decoder with token cross-entropy, teacher forcing and label smoothing. Decoder self-attention masks future tokens. Sinusoidal positions supply ordering that token mixing otherwise lacks.

## Experimental design

WMT 2014 English–German and English–French, comparisons against published systems, architectural ablations, and a separate English constituency-parsing experiment.

## Main results

The big configuration reports 28.4 BLEU on English–German. For English–French, the proceedings Table 2 and §6.1 report 41.0. The arXiv v7 abstract and Table 2 give 41.8, while its §6.1 still reports 41.0. Attribute the value to the exact source location. Table 1 compares per-layer operations and path length.

## Limitations and assumptions

BLEU and hardware-specific training cost establish evidence on specific datasets. Dense global mixing scales poorly with fine space–time grids. Attention weights carry no conservation or causal guarantee.

## Reproducibility

Paper documents tokenization choices, learning-rate schedule, model sizes and hardware. Compare on the same preprocessing, BLEU convention, and sequence budget. Training was not rerun for this vault.

## Relevance to groundwater and environmental modeling

Attention could fuse time-varying rainfall and pumping with spatial geology or encode irregular monitoring locations. Geometry, units and missingness need explicit encoding.

## Connections

[[nguyen2023]] aggregates variables at each patch. [[herde2024]] adapts hierarchical windowed attention to PDE operator learning. Bahdanau precedes the scaled dot-product formulation.

## Questions for independent study

Derive the softmax scaling. Estimate attention memory for a 256×256 grid split into 8×8 patches. How would causal masking work for variables sampled at different times?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/representation/Vaswani_2017_AttentionIsAllYouNeed.pdf) (conference proceedings).
