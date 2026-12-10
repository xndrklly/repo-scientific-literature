---
citekey: bommasani2021
year: 2021
tags:
  - paper-note
  - foundation
---

# On the Opportunities and Risks of Foundation Models

## Bibliographic record

Bommasani, Rishi; Hudson, Drew A.; Adeli, Ehsan; Altman, Russ; Arora, Simran; von Arx, Sydney; Bernstein, Michael S.; Bohg, Jeannette; Bosselut, Antoine; Brunskill, Emma; Brynjolfsson, Erik; Buch, Shyamal; Card, Dallas; Castellon, Rodrigo; Chatterji, Niladri; Chen, Annie; Creel, Kathleen; Davis, Jared Quincy; Demszky, Dora; Donahue, Chris; Doumbouya, Moussa; Durmus, Esin; Ermon, Stefano; Etchemendy, John; Ethayarajh, Kawin; Fei-Fei, Li; Finn, Chelsea; Gale, Trevor; Gillespie, Lauren; Goel, Karan; Goodman, Noah; Grossman, Shelby; Guha, Neel; Hashimoto, Tatsunori; Henderson, Peter; Hewitt, John; Ho, Daniel E.; Hong, Jenny; Hsu, Kyle; Huang, Jing; Icard, Thomas; Jain, Saahil; Jurafsky, Dan; Kalluri, Pratyusha; Karamcheti, Siddharth; Keeling, Geoff; Khani, Fereshte; Khattab, Omar; Koh, Pang Wei; Krass, Mark; Krishna, Ranjay; Kuditipudi, Rohith; Kumar, Ananya; Ladhak, Faisal; Lee, Mina; Lee, Tony; Leskovec, Jure; Levent, Isabelle; Li, Xiang Lisa; Li, Xuechen; Ma, Tengyu; Malik, Ali; Manning, Christopher D.; Mirchandani, Suvir; Mitchell, Eric; Munyikwa, Zanele; Nair, Suraj; Narayan, Avanika; Narayanan, Deepak; Newman, Ben; Nie, Allen; Niebles, Juan Carlos; Nilforoshan, Hamed; Nyarko, Julian; Ogut, Giray; Orr, Laurel; Papadimitriou, Isabel; Park, Joon Sung; Piech, Chris; Portelance, Eva; Potts, Christopher; Raghunathan, Aditi; Reich, Rob; Ren, Hongyu; Rong, Frieda; Roohani, Yusuf; Ruiz, Camilo; Ryan, Jack; Ré, Christopher; Sadigh, Dorsa; Sagawa, Shiori; Santhanam, Keshav; Shih, Andy; Srinivasan, Krishnan; Tamkin, Alex; Taori, Rohan; Thomas, Armin W.; Tramèr, Florian; Wang, Rose E.; Wang, William; Wu, Bohan; Wu, Jiajun; Wu, Yuhuai; Xie, Sang Michael; Yasunaga, Michihiro; You, Jiaxuan; Zaharia, Matei; Zhang, Michael; Zhang, Tianyi; Zhang, Xikun; Zhang, Yuhui; Zheng, Lucia; Zhou, Kaitlyn; Liang, Percy (2021). **On the Opportunities and Risks of Foundation Models**. arXiv:2108.07258. [Primary record](https://arxiv.org/abs/2108.07258)

## Evidence basis

Full-text report, arXiv:2108.07258 v3, introduction and relevant adaptation, evaluation and systems sections. [Source assessed](https://arxiv.org/pdf/2108.07258v3)

## Research question

What changes when many applications depend on a common broadly pretrained model?

## Principal contributions

Defines foundation models around broad data, scale and adaptation. Explains transfer, homogenization, evaluation burdens, and correlated failures across downstream applications.

## Mathematical foundations

Use $\theta_0=\arg\min_\theta\mathbb E_{x\sim P_{\text{pre}}}\ell_{\text{pre}}(\theta;x)$ and task-specific adaptation $\theta_j=A(\theta_0,D_j)$ as a template. The report offers conceptual synthesis and taxonomies, with heterogeneous methods across its chapters.

## Methodology

Multidisciplinary survey and agenda. Discusses self-supervision, fine-tuning and prompting, infrastructure, quality and governance.

## Experimental design

No unified controlled experiment. The report draws evidence from existing systems and examples across modalities and domains.

## Main results

Provides the vocabulary and analytical framework for evaluating whether a scientific model has broad and reusable capabilities. Model-level deficiencies can propagate across applications that share a backbone.

## Limitations and assumptions

Broad definition leaves thresholds for diversity and successful transfer to operational evaluation. Many observations come from language and vision circa 2021.

## Reproducibility

Public report and citations support audit of concepts. Reproducing cited numbers requires inspecting each referenced study and its version.

## Relevance to groundwater and environmental modeling

Frame claims around diverse targets, held-out system classes, and adaptation budgets. Carry common sources of physical bias into downstream uncertainty checks.

## Connections

[[he2022]] illustrates self-supervised adaptation. [[herde2024]] and [[bodnar2025]] operationalize reuse in different scientific domains.

## Questions for independent study

What would count as a distinct downstream task in groundwater? Which failures would be shared across well forecasting and parameter inversion?

[[FOUNDATIONAL_LITERATURE]] · [[READING_QUEUE]]

<!-- local-pdf -->
Local copy · [PDF](../pdfs/foundation-models/Bommasani_2021_FoundationModels.pdf) (arXiv v3).
