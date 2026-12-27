---
permalink: /software/
title: "Software" # <i class="fa fa-code" aria-hidden="true"></> <i class="fa fa-code-fork" aria-hidden="true"></i> <i class="fa fa-terminal" aria-hidden="true"></i> 
layout: archive
author_profile: true
---

---

- [Balans](https://coin-or.github.io/balans/) — Online Learning Meta-Solver for Decision Making  <br> <span style="color:green">Best paper nominee at IJCAI. Contributed to the COIN-OR Open-Source Foundation.</span> 
- [Forge](https://skadio.github.io/forge/) — Foundational Optimization Representations <br> <span style="color:green">The first foundational pre-trained model for mixed-integer programs. Generalizes across problems, sizes, and tasks.</span>
- [Mab2Rec](https://fidelity.github.io/mab2rec) — Bandit-based Recommender Systems <br> <span style="color:green">Downloaded more than **3M+** times in the AI community. Deployed by enterprises worldwide.</span>
- [Text2Model](https://skadio.github.io/text2model/) — LLM Modeling Copilots <br> <span style="color:green">Streamline LLM copilot development, evaluation, and deployment.</span>
- [StarLens](https://skadio.github.io/starlens/) — Search and explore your GitHub stars. <br><span style="color:green">Semantic search in the browser via quantized MiniLM  Transformers.js running ONNX in WebAssembly.</span>

---

<details markdown="1">
   <summary>All Software</summary>

### LLMs, Agents & Co-Pilots
- [Text2Model](https://skadio.github.io/text2model/): LLM Modeling Copilots
- [Learn2Zinc](https://skadio.github.io/text2model/#learn2zinc): Fine-Tuning Small Language Models
- [Gala](https://skadio.github.io/text2model/#gala): Global LLM Agents
- [Text2Zinc](https://skadio.github.io/text2model/#text2zinc): A Cross-Domain Dataset for Modeling Optimization and Satisfaction Problems in MiniZinc
- [iCBS](https://skadio.github.io/text2model/#icbs): iterative Combinatorial Brain Surgeon

---

### Responsible AI

- [BoolXAI](https://fidelity.github.io/mab2rec/#boolxai): Explainable AI using expressive Boolean formulas
- [Jurity](https://fidelity.github.io/mab2rec/#jurity): Fairness and bias mitigation, and recommender system evaluation techniques

---

### Personalization & Recommender Systems

- [Mab2Rec](https://fidelity.github.io/mab2rec) End-to-end framework for building bandits-based recommenders from raw interaction data to feature generation, model evaluation and deployment
- [MABWiser](https://fidelity.github.io/mab2rec/#mabwiser) Parallelizable, contextual multi-armed bandits library with simulation capabilities

---

### Natural Language Processing

- [Ner4Opt](https://skadio.github.io/text2model/#ner4opt): Named-entity extraction for optimization
- [TextWiser](https://fidelity.github.io/mab2rec/#textwiser) Text featurization NLP library that unifies several text embedding techniques

---

### Pattern Mining 

- [Seq2Pat](https://fidelity.github.io/mab2rec/#seq2pat) Sequence-to-Pattern generation library to find frequent patterns from large sequence databases. Joint work with CMU 

---

### Feature Selection 

- [Selective](https://fidelity.github.io/mab2rec/#selective) A white-box feature selection library that supports unsupervised and supervised selection methods for classification and regression tasks
- [FSiHD](http://users.spa.aalto.fi/jpohjala/featureselection/) Feature Selection in High-Dimensional Classification. <span style="color:green">The bronze winner</span> at the [Interspeech Speaker Trait Challenge in 2012](http://www5.informatik.uni-erlangen.de/Forschung/Publikationen/2012/Schuller12-TI2.pdf). [Computer Speech & Language'15](https://www.sciencedirect.com/science/article/abs/pii/S0885230813001113), [Interspeech'12](https://users.aalto.fi/~jpohjala/publications/is12stc.pdf)

---

### Combinatorial Optimization & Satisfaction
- [Balans: Bandit-based Adaptive Large-Neighborhood Search](https://coin-or.github.io/balans/) Meta solver for mixed-integer programming problems using online learning
- [Explorateur: State-Space-Search](https://github.com/skadio/explorateur)
- [PathFinder: CP Decomposition for Capacitated Vehicle Routing with Time-Windows (CVRP-TW)](https://github.com/skadio/pathfinder) <span style="color:green">This solver was a finalist of the 2018 AIMMS/MOPTA Modelling Competition</span> Constraint programming based decomposition approach to solve a realistic variant of the vehicle routing problem. 
- [3S: Satisfiability Solver Selector](https://sites.google.com/site/yurimalitsky/downloads). <span style="color:green">This solver won 2 gold and 7 medals in total</span> at the [International SAT Solver Competition in 2011](http://www.satcompetition.org/). [CP'11](https://link.springer.com/chapter/10.1007%2F978-3-642-23786-7_35), [SAT'11](http://link.springer.com/chapter/10.1007%2F978-3-642-21581-0_33)
- [Hegel: Dialectic Search Solver for Set Cover Problem](https://github.com/skadio/hegel) Dialectic search based local search approach for solving Set Covering Problems. [CP'09](https://link.springer.com/chapter/10.1007/978-3-642-04244-7_39)
  
--- 

### Algorithm Configuration & Portfolios

- [ISAC: Instance-Specific Algorithm Configuration](https://sites.google.com/site/yurimalitsky/downloads). Algorithm Portfolio based on the Instance-Specific Algorithm Configuration (ISAC) approach. [ECAI'10](https://ebooks.iospress.nl/publication/5873)
- [GGA: Gender-based Genetic Algorithm for Parameter Tuning](https://github.com/OPTANO/optano.algorithm.tuner). A state-of-the-art parameter tuning and algorithm configuration tool based on genetic algorithms. It is the backbone of many competition-winning constraint solvers and algorithm portfolios. Re-implemented and now maintained by [Optano GmbH](https://optano.com/). [CP'09](http://link.springer.com/chapter/10.1007%2F978-3-642-04244-7_14)
- [DASH: Dynamic Adaptive Search Heuristics & Non-Model Based Search Guidance](https://github.com/skadio/set-partitioning-instance-generator) Set Partitioning Problem (SPP) Benchmark Instance Generator. [EJOR'16](http://link.springer.com/article/10.1007%2Fs10601-015-9211-0), [AAAI'12](http://www.aaai.org/ocs/index.php/AAAI/AAAI12/paper/view/5082)
- [ASLib: Algorithm Selection Library](https://github.com/coseal/aslib_data). This library consists of scenarios and instances for benchmarking from different domains, such as SAT, CSP, and ASP. 
