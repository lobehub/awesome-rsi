<p align="center">
  <a href="https://github.com/lobehub/awesome-rsi">
    <picture>
      <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/awesome-rsi-dark-mobile.webp">
      <source media="(max-width: 600px)" srcset="assets/awesome-rsi-light-mobile.webp">
      <source media="(prefers-color-scheme: dark)" srcset="assets/awesome-rsi-dark.webp">
      <img src="assets/awesome-rsi-light.webp" width="836" alt="An AI system tests proposed changes to its model, memory, tools, training code or evaluation against a baseline. A persistent update carries a change into new tasks. A recursive update also revises how the system proposes and tests changes.">
    </picture>
  </a>
</p>

<h1 align="center">Awesome RSI (Recursive Self-Improvement)</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
</p>

Recursive Self-Improvement (RSI) refers to processes in which AI systems improve their own capabilities and can also improve the mechanisms that generate subsequent improvements.

<p align="center">
  <a href="#fundamentals--getting-started">Start with three papers</a> ·
  <a href="docs/evidence-comparison.md">Compare the evidence</a> ·
  <a href="#self-modifying--self-evolving-systems">Explore self-improving systems</a> ·
  <a href="#direct-rsi--self-improvement-evaluations">Browse RSI evaluations</a> ·
  <a href="https://github.com/lobehub/awesome-rsi/issues/new?template=suggest-resource.yml">Suggest a paper</a>
</p>

<!-- whats-new:start -->
| Added      | What's New                                                                                                      | Review                                                  |
| ---------- | --------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| 2026-12-27 | In **battle.training Bench v1.1**, the final controller outscored the initial one in 13 of 15 valid pilot runs. | [#243](https://github.com/lobehub/awesome-rsi/pull/243) |
| 2026-12-27 | **ForgeKernel** sped up an H100 attention kernel by 9.9% in one round and a further 4.2% in the next.           | [#244](https://github.com/lobehub/awesome-rsi/pull/244) |
| 2026-12-27 | In **Learning to Share, Not to Reason**, agents shared every private fact in about 86% of runs, up from 0%.     | [#247](https://github.com/lobehub/awesome-rsi/pull/247) |
<!-- whats-new:end -->

[All releases](https://github.com/lobehub/awesome-rsi/releases)

## Contents

- [Scope & Terminology](#scope--terminology)
- [Fundamentals & Getting Started](#fundamentals--getting-started)
- [Model-level RSI](#model-level-rsi)
  - [Self-Training & Self-Reward](#self-training--self-reward)
  - [Synthetic Data & Self-Distillation](#synthetic-data--self-distillation)
  - [Self-Play & Iterative Fine-tuning](#self-play--iterative-fine-tuning)
  - [Self-Taught Reasoning](#self-taught-reasoning)
- [Harness-level RSI](#harness-level-rsi)
  - [Prompt & Program Optimization](#prompt--program-optimization)
  - [Context & Memory Evolution](#context--memory-evolution)
  - [Harness & Scaffold Evolution](#harness--scaffold-evolution)
  - [Extensible Harness Substrates](#extensible-harness-substrates)
  - [Self-Verification & Self-Correction — Enabling Foundations](#self-verification--self-correction--enabling-foundations)
  - [Self-Evolving Agent Frameworks](#self-evolving-agent-frameworks)
- [Multi-Agent Self-Improvement](#multi-agent-self-improvement)
  - [Co-Evolution](#co-evolution)
  - [Inference-time Debate](#inference-time-debate)
- [Coding / Software-Engineering Self-Improvement](#coding--software-engineering-self-improvement)
  - [Self-Modifying Coding Agents](#self-modifying-coding-agents)
  - [Iterative Repair & Training](#iterative-repair--training)
- [Automated AI R&D](#automated-ai-rd)
- [Infrastructure-level RSI](#infrastructure-level-rsi)
  - [Inference & Serving Engine Self-Improvement](#inference--serving-engine-self-improvement)
  - [Training Infrastructure Self-Improvement](#training-infrastructure-self-improvement)
  - [GPU Kernel Self-Improvement](#gpu-kernel-self-improvement)
  - [Infrastructure Optimization Benchmarks](#infrastructure-optimization-benchmarks)
- [Embodied & Physical Self-Improvement](#embodied--physical-self-improvement)
- [Evolutionary & Open-Ended RSI](#evolutionary--open-ended-rsi)
- [Safety, Alignment & Theory](#safety-alignment--theory)
  - [Supporting Safety Foundations](#supporting-safety-foundations)
- [Introspection & Self-Modeling](#introspection--self-modeling)
- [Benchmarks & Evaluations](#benchmarks--evaluations)
  - [Direct RSI & Self-Improvement Evaluations](#direct-rsi--self-improvement-evaluations)
  - [Frontier Lab Self-Improvement & AI R&D Evaluation Frameworks](#frontier-lab-self-improvement--ai-rd-evaluation-frameworks)
  - [AI R&D Capability Proxies](#ai-rd-capability-proxies)
  - [Agent Capability Proxies](#agent-capability-proxies)
- [Frameworks & Tools](#frameworks--tools)
  - [Self-Modifying / Self-Evolving Systems](#self-modifying--self-evolving-systems)
  - [Harness / Memory / Skill Evolution](#harness--memory--skill-evolution)
  - [Automated Search / AI R&D](#automated-search--ai-rd)
  - [Inference & Serving Optimization](#inference--serving-optimization)
- [Blog Posts & Discussions](#blog-posts--discussions)
- [Talks & Videos](#talks--videos)
- [Related Awesome Lists](#related-awesome-lists)
- [Citation](#citation)
- [Star History](#star-history)

## Scope & Terminology

The list also covers bounded forms of self-improvement and techniques that support them. A system can span several categories. We use the following distinctions:

**Self-refinement** — improves the current output without a persistent change to the system.

**Persistent self-improvement** — changes to weights, memory, skills, prompts, harness, or code that carry into the next round.

**Recursive self-improvement** — the mechanism that produces improvements is itself the object of improvement.

**RSI substrate** — exposes an agent's own structure as a modifiable object, but does not necessarily form an automatic self-improvement loop by default.

<!--lint disable no-emphasis-as-heading-->

**Evidence of self-improvement**

<!--lint enable no-emphasis-as-heading-->

[Compare the evidence for self-improvement](docs/evidence-comparison.md) to see whether agents make better updates, retain gains and catch mistakes. Check [when an update pays for itself](docs/evidence-comparison.md#efficiency) and [whether gains grow from round to round](docs/evidence-comparison.md#acceleration).

Use the [research artifact index](docs/research-artifacts.md) to find code, data, model weights and evaluation scripts for each comparison.

Evidence should be distinguished at three levels:

**Task gain** — The system produces better task outputs or scores, without necessarily demonstrating a persistent change to the system.

**Retained gain** — A persistent update to weights, memory, skills, prompts, harness, or code improves future performance, preferably demonstrated on independent or held-out tasks.

**Improver gain** — A modification to the improvement-producing mechanism enables it to generate more effective subsequent updates, supported by controlled comparisons under comparable resource budgets.

**Structural recursion vs. demonstrated improvement** — A recursive dependency or self-referential architecture does not by itself establish that the improvement mechanism has become more effective.

For each system, relevant cross-cutting dimensions include the update target, feedback source, retained artifact, externally fixed conditions, and validation method.

## Fundamentals & Getting Started

Start with one survey and two systems that change in different ways.

**1. What improves?** The survey [From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/pdf/2607.07663) gives two questions to carry into the other papers. What does the system change, and which steps still depend on a human?

**2. What carries over to the next round?** In [STaR](https://arxiv.org/pdf/2203.14465), the model generates explanations and fine-tunes on those that yield a correct answer. Follow one question it initially gets wrong and watch how the supplied answer helps produce an explanation for the next training round.

**3. How is a code change tested and reused?** The [Darwin Gödel Machine](https://arxiv.org/pdf/2505.22954) evaluates modified coding agents on benchmarks and keeps an archive of agents. Trace how an archived version can become the starting point for another edit.

The papers below cover the foundations and surveys in more depth.

- [A Survey of Self-Evolving Agents: On Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046) - Surveys what, when, and how foundation-model agents can evolve across models, memory, tools, and architectures. (TMLR 2026)
- [Diving into Reliable Self-Evolving Agents: A Survey](https://doi.org/10.20944/preprints202609.0913.v1) - Distinguishes changes to an agent, its improver, and its evaluation criteria, and describes what independent evidence each change requires. (Preprints.org preprint 2026)
- [Generalized Agent Iteration: One Formal Framework for Iterative Policy Improvement and Recursive Self-Improvement](https://arxiv.org/abs/2609.13406) - Places iterative policy improvement and recursive self-improvement on one pair of axes, separating them by whether the improving mechanism is part of the agent and whether the evaluation standard is grounded outside it. (arXiv 2026)
- [Recursive Self-Improvement in AI: A Survey](https://www.preprints.org/manuscript/202609.2680) - Synthesizes 404 references on recursive self-improvement, distinguishing task gains, retained capabilities, and improvements to update mechanisms while examining evidence from independent testing, transfer, and resource-controlled evaluations. (Preprints.org preprint 2026)
- [Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663) - Surveys recent self-improvement work by update target and loop closure while separating bounded refinement from open-ended RSI. (arXiv 2026)
- [Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864) - Reviews 720 outcome series from 55 studies of model weight updates on math and programming tasks, finding diminishing average gains in the 31 series that report the first three rounds. (arXiv 2026)
- [Recursive Self-Improvement (RSI) Since 1987](https://people.idsia.ch/~juergen/recursive-self-improvement.html) - Schmidhuber reviews self-modifying policies and Gödel machines and argues that fully recursive improvement would also require systems to improve their own hardware. (IDSIA Technical Note 2026)
- [Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093) - Reframes safety as whether properties survive the accumulation and cross-context reuse of experience, and maps the field with a transition-centered framework, finding strong evidence for blocking bad state at entry but little for repairing descendants after adaptation resumes. (arXiv 2026)
- [Self-evolving Embodied AI](https://arxiv.org/abs/2602.04411) - Defines the self-evolving embodied AI paradigm across memory self-updating, task self-switching, environment self-prediction, embodiment self-adaptation, and model self-evolution, and systematically reviews work on each component. (arXiv 2026)
- [Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104) - Unifies self-improving agents through a system-level view of foundation-model and scaffold updates. (arXiv 2026)
- [A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems](https://arxiv.org/abs/2508.07407) - Organizes agent evolution around feedback loops, update targets, domain applications, evaluation, and safety. (arXiv 2025)
- [A Survey on Self-Evolution of Large Language Models](https://arxiv.org/abs/2404.14387) - Presents a four-stage taxonomy of experience acquisition, refinement, updating, and evaluation for self-evolving LLMs. (arXiv 2024)
- [A Formulation of Recursive Self-Improvement and Its Possible Efficiency](https://arxiv.org/abs/1805.06610) - Gives a formal definition of a restricted RSI system and analyzes when efficient recursive improvement is computable. (arXiv 2018)
- [From Seed AI to Technological Singularity via Recursively Self-Improving Software](https://arxiv.org/abs/1502.06512) - Defines RSI software, surveys prior approaches, and proposes convergence concepts and computational limits. (arXiv 2015)
- [The Singularity: A Philosophical Analysis](https://consc.net/papers/singularity.pdf) - Develops a rigorous philosophical case for an intelligence explosion and examines its assumptions and consequences. (Journal of Consciousness Studies 2010)
- [Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048) - Defines a fully self-referential machine that rewrites itself after proving a modification improves expected utility. (Artificial General Intelligence book 2006)
- [Optimal Ordered Problem Solver](https://arxiv.org/abs/cs/0207097) - Introduces an asymptotically optimal program-search system that reuses solutions to accelerate later problem solving. (Machine Learning 2004)
- [Shifting Inductive Bias with Success-Story Algorithm, Adaptive Levin Search, and Incremental Self-Improvement](https://people.idsia.ch/~juergen/mljssalevin/) - Lets a learner change how often it edits its own policy and roll back edits using long-term reward rates, with a published final program but no verified training trace. (Machine Learning 1997)
- [Evolutionary Principles in Self-Referential Learning, or on Learning How to Learn: The Meta-Meta-... Hook](https://people.idsia.ch/~juergen/diploma1987ocr.pdf) - Describes early meta-evolution and self-referential learning mechanisms that recursively improve learning methods. (Diploma thesis 1987)
- [Speculations Concerning the First Ultraintelligent Machine](https://www.sciencedirect.com/science/article/pii/S0065245808604180) - Introduces the intelligence-explosion argument in which a machine capable of improving machine design triggers accelerating capability gains. (Advances in Computers 1965)

## Model-level RSI

Methods that improve model weights or training behavior through self-generated feedback, data, or reasoning, including canonical enabling methods later reused in persistent self-improvement loops.

### Self-Training & Self-Reward

- [DRACO: Fine-Grained Credit Assignment with Dynamic Rubrics for Long-Horizon Agent Training](https://arxiv.org/abs/2609.04094) - Trains long-horizon tool-using agents with reinforcement learning from rubric scores assigned by an LLM judge instead of ground-truth outcomes, redistributing each score over the steps behind every criterion, and shows that the policy model can act as its own judge and still reach verifier-trained performance. (arXiv 2026)
- [EvoLM: Self-Evolving Language Models through Co-Evolved Discriminative Rubrics](https://arxiv.org/abs/2605.03871) - Alternately trains one model to generate discriminative rubrics and improve its policy from rubric-conditioned rewards without human annotations or external reward models. (arXiv 2026)
- [FinEvo: Recursive Self-Improvement for Long-Horizon Financial Modeling](https://arxiv.org/abs/2611.28239) - Trains a model on financial workbook tasks it generates and refines using cell-level verification, with 20 example tasks released from a workflow whose full 110-task evaluation requires authorized data. (arXiv 2026)
- [Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885) - Reports higher held-out math accuracy after Qwen3.5-27B edits its own weights without gradients, with each session starting from the same base weights and no verified public release of the evaluation harness. (arXiv 2026)
- [LoopRPT: Reinforcement Pre-Training for Looped Language Models](https://arxiv.org/abs/2603.19714) - Rewards intermediate reasoning steps for predicting the next token relative to a moving average of the model’s own weights, with trained checkpoints unavailable for independent evaluation. (NeurIPS 2026)
- [R³ = RSI Freedom? One Model, Three Roles, and the Ability to Improve the Improver](https://arxiv.org/abs/2612.35479) - Tests whether an evolved proposer starting from the same editor weights produces a better weight editor for a math solver, with mixed results across two development tasks. (arXiv 2026)
- [RecurSE: Bounded Recursive Self-Evaluation for LLM Rubric Judges](https://arxiv.org/abs/2608.24231) - Trains LLM rubric judges via closed-loop self-evaluation with synchronized-policy checker rewards that use no external gold labels in the RL reward, while PAV early stopping monitors reward validity on a 100-example human-verified validation holdout. (arXiv 2026)
- [Recursive Self-Editing: LLMs Program Their Own Weight Edits for Self-Improvement](https://arxiv.org/abs/2611.29513) - SelfWrite lets a model program low-rank edits to its own weights and carry accepted edits into the next round, with no verified public release of the edit programs or checkpoints from the five-generation experiment. (arXiv 2026)
- [Survival is the Only Reward: Sustainable Self-Training Through Environment-Mediated Selection](https://arxiv.org/abs/2601.12310) - Iteratively fine-tunes a coding agent on its own container-cleanup trajectories selected by measured disk-space recovery, supplemented with external rehearsal data. (arXiv 2026)
- [RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://arxiv.org/abs/2309.00267) - Studies reinforcement learning from AI-generated preferences as a scalable alternative to direct human feedback. (ICML 2024)
- [Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](https://arxiv.org/abs/2401.01335) - Iteratively improves one language model through self-play preference learning without additional human annotations. (ICML 2024)
- [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) - Trains language models to generate and judge their own instruction-following data over repeated alignment rounds. (ICML 2024)

### Synthetic Data & Self-Distillation

- [Beyond Self-Consistency: Recursive Self-Improvement at Test Time](https://arxiv.org/abs/2611.30965) - TT-RSI refines solutions at test time and distills them into model weights without labels, with [training code and data](https://github.com/uanu2002/TT-RSI) available for AIME26 and HMMT26 among the five reported benchmarks. (arXiv 2026)
- [Evolve to Learn: Gradient-aligned experience evolution for model self-improvement](https://arxiv.org/abs/2611.32390) - Uses gradient alignment to select generated experience for self-distillation, with the authors reporting stronger post-distillation results than selection by validation accuracy and code still pending release. (arXiv 2026)
- [Recurrent Self-Improvement: Dynamic Cross-Loop On-Policy Distillation for Looped Language Models](https://arxiv.org/abs/2610.10623) - Distills the model’s final-loop predictions into an intermediate loop on student-generated rollouts, refreshing the teacher after each shared-weight update, with trained checkpoints pending release. (arXiv 2026)
- [Recursive Synthesis for Long-Horizon Terminal Tasks](https://arxiv.org/abs/2608.05466) - Treats accepted tasks as seeds for the next round, generating increasingly difficult terminal tasks used for SFT and PPO as enabling work rather than strict RSI. (arXiv 2026)
- [ReSAIL: Mitigating Collapse in Iterative Agent Self-Distillation](https://arxiv.org/abs/2609.39306) - Mitigates performance collapse in iterative agent self-distillation by learning selectively from deployment experience and preserving the student's ability to supervise the next cycle. (arXiv 2026)
- [Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models](https://arxiv.org/abs/2312.06585) - Iteratively samples, filters, and retrains on model-generated solutions to scale self-training beyond human demonstrations. (TMLR 2024)
- [Self-Alignment with Instruction Backtranslation](https://arxiv.org/abs/2308.06259) - Generates instructions for unlabeled model-written documents and fine-tunes on the resulting synthetic instruction-response pairs. (ICLR 2024)
- [Large Language Models Can Self-Improve](https://arxiv.org/abs/2210.11610) - Uses high-confidence model-generated answers as pseudo-labels for iterative fine-tuning on reasoning tasks. (EMNLP 2023)
- [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560) - Bootstraps instruction-following data from a model's own generations and filters it before fine-tuning. (ACL 2023)

### Self-Play & Iterative Fine-tuning

- [Learning to Self-Evolve](https://arxiv.org/abs/2603.18620) - Uses reinforcement learning to teach models how to edit their own contexts for stronger performance on future tasks. (arXiv 2026)
- [MetaRSI / RSI2: A Meta-Recursive Self-Improving System for Recursive Self-Improving Systems Themselves](https://arxiv.org/abs/2609.06396) - Composes data, harness, and model improvement as scheduled operators whose order a two-axis optimizer sets, under a meta-level policy that revises the schedule itself across terms. (arXiv 2026)
- [Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits](https://arxiv.org/abs/2612.07676) - Follows math policies trained over successive generations with binary answer checks and releases 97 adapters, with some inputs needed for exact training replay available only separately. (arXiv 2026)
- [Preserving Task Principles in Recursive Self-Play](https://arxiv.org/abs/2612.14114) - Studies principle forgetting in recursive self-play and proposes retention constraints and gradient projection to preserve learned task principles, with the public code snapshot missing the API-Bank training launcher's required script and no released benchmark outputs or weights. (arXiv 2026)
- [Search-RSI: Expanding Search Worlds Along Multimodal Agents' Capability Frontier](https://arxiv.org/abs/2611.27780) - Trains a multimodal search agent by expanding its tasks and retrievable evidence, with a reported 9B six-benchmark mean of 69.1 versus 65.9 with a frozen improver and no verified release of the round-specific indexes or trained weights. (arXiv 2026)
- [SERPO: Self-Evolving Rubric Policy Optimization for Open-Ended Test-Time Reinforcement Learning](https://arxiv.org/abs/2607.26873) - Co-evolves response evidence, query-specific rubrics, and policy parameters in a closed test-time reinforcement-learning loop. (arXiv 2026)
- [Teaching LLMs to Self-Evolve: Cultivating Core Meta-Skills with Reinforcement Learning](https://arxiv.org/abs/2607.21971) - Trains MetaEvolve's reflection and feedback-driven refinement skills before applying inference-time evolutionary search to open-ended optimization. (arXiv 2026)
- [TEMPO: Scaling Test-time Training for Large Reasoning Models](https://arxiv.org/abs/2604.19295) - Interleaves model-parameter updates on unlabeled test questions with periodic critic recalibration on labeled data to sustain test-time improvement. (arXiv 2026)
- [Meta-Rewarding Language Models: Self-Improving Alignment with LLM-as-a-Meta-Judge](https://arxiv.org/abs/2407.19594) - Lets a language model judge its own judgments and iteratively improve both evaluation and instruction-following ability. (EMNLP 2025)
- [Self-Adapting Language Models](https://arxiv.org/abs/2506.10943) - Introduces SEAL, which generates its own update data and fine-tuning directives to adapt model weights to new tasks. (NeurIPS 2025)
- [Self-Improvement in Language Models: The Sharpening Mechanism](https://arxiv.org/abs/2412.01951) - Formalizes self-improvement as amortizing a model's verifier-guided search into a sharper post-trained policy. (ICLR 2025)
- [Self-Play Preference Optimization for Language Model Alignment](https://arxiv.org/abs/2405.00675) - Frames alignment as a two-player game and iteratively updates a policy toward a preference-model Nash equilibrium. (ICLR 2025)
- [SELF: Self-Evolution with Language Feedback](https://arxiv.org/abs/2310.00533) - Repeats self-feedback, response refinement, filtering, and fine-tuning so an LLM progressively improves on unlabeled instructions. (arXiv 2023)

### Self-Taught Reasoning

- [rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) - Couples Monte Carlo tree search with self-evolved training data and a process preference model to improve mathematical reasoning. (ICML 2025)
- [Quiet-STaR: Language Models Can Teach Themselves to Think Before Speaking](https://arxiv.org/abs/2403.09629) - Trains language models to generate useful internal rationales throughout arbitrary text rather than only on question-answer tasks. (COLM 2024)
- [STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) - Alternates rationale generation, answer filtering, rationalization, and fine-tuning to bootstrap reasoning ability. (NeurIPS 2022)

## Harness-level RSI

Methods that improve prompts, memory, verification, tools, or agent policies around a model.

### Prompt & Program Optimization

- [SelfOp: An Optimization Algorithm for Self-Improving Security Agents](https://arxiv.org/abs/2609.22792) - Studies how a frozen security agent's written context changes across iterations and compares successive context versions on held-out tasks. (arXiv 2026)
- [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) - Uses a meta-agent to invent and iteratively improve agent architectures represented as executable code. (ICLR 2025)
- [TextGrad: Automatic "Differentiation" via Text](https://arxiv.org/abs/2406.07496) - Backpropagates textual feedback through compound AI systems to optimize prompts, code, and other textual variables. (Nature 2025)
- [Language Agent Tree Search Unifies Reasoning, Acting, and Planning in Language Models](https://arxiv.org/abs/2310.04406) - Combines Monte Carlo tree search, model-based value estimates, environment feedback, and self-reflection without updating base weights. (ICML 2024)
- [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) - Introduces OPRO, which iteratively proposes and evaluates natural-language solutions and prompts from a history of scored attempts. (ICLR 2024)
- [Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797) - Evolves both task prompts and the mutation prompts that generate future prompt improvements. (ICML 2024)
- [Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304) - Demonstrates an LLM-written scaffolding program that improves the program responsible for making further improvements. (COLM 2024)
- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) - Compiles declarative LM programs by optimizing prompts and demonstrations against a user-defined metric. (NeurIPS 2023 R0-FoMo Workshop)

### Context & Memory Evolution

- [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618) - Evolves context as a structured playbook through generation, reflection, and curation while avoiding destructive context collapse. (ICLR 2026)
- [AnchorGUI: Asymmetric Memory for Dual-Scale Learning in GUI Navigation](https://arxiv.org/abs/2609.15457) - Turns unexpected GUI outcomes into visual evidence for immediate correction and reusable strategies that help agents avoid repeating mistakes across attempts. (ECCV 2026)
- [Discovering Effective Agent Memory Designs through Program Evolution](https://arxiv.org/abs/2611.17068) - Evolves executable agent memory programs from minimal seeds and tests whether their retrieval and evidence-composition routines transfer across memory systems. (arXiv 2026)
- [EvolveR: Self-Evolving LLM Agents through an Experience-Driven Lifecycle](https://arxiv.org/abs/2510.16079) - Distills interaction trajectories into reusable strategic principles, retrieves them during future tasks, and reinforces the agent policy in a closed experience loop. (ICML 2026)
- [From Procedural Skills to Strategy Genes: Towards Experience-Driven Test-Time Evolution](https://arxiv.org/abs/2604.15097) - Compares experience representations across 4,590 controlled trials and finds that compact, editable Genes provide stronger test-time control and carry accumulated failure history better than documentation-oriented Skill packages. (arXiv 2026)
- [History-Aware and Scope-Constrained Skill Evolution for Coding Agents](https://arxiv.org/abs/2612.28888) - EvoGraph tracks skill revisions and limits retrieval and updates by repository to curb cross-project errors, with published task orders but unverified run histories. (arXiv 2026)
- [Learning to Continually Learn via Meta-learning Agentic Memory Designs](https://arxiv.org/abs/2602.07755) - Uses a meta-agent to discover executable memory schemas and retrieval and update mechanisms that continually improve from experience. (arXiv 2026)
- [Live-Evo: Online Evolution of Agentic Memory from Continuous Feedback](https://arxiv.org/abs/2602.02369) - Walks through a [forecasting example](https://ag2ai.github.io/live-evo-page/#demo) in which observed outcomes update both stored experience and the guidance used to retrieve it. (arXiv 2026)
- [Lucky Runs or Real Lessons? Evidence-Gated Memory for Self-Improving Multimodal Agents](https://arxiv.org/abs/2612.32088) - Compares repeated and single evaluations of memories extracted from multimodal reasoning failures, finding that higher validation accuracy can coincide with worse test accuracy. (arXiv 2026)
- [Meta Context Engineering via Agentic Skill Evolution](https://arxiv.org/abs/2601.21557) - A bi-level framework that co-evolves context-engineering skills and context artifacts, replacing static context-engineering heuristics with agentic skill evolution. (ICML 2026)
- [RSIAgent: Autonomous Exploration for Recursive Self-improvement in New Environments](https://arxiv.org/abs/2609.15364) - Coordinates curriculum, actor, and verifier agents to explore an unfamiliar environment and freezes reusable causal knowledge in memory, improving open-source models on OSWorld-v2 and Agent's Last Exam without parameter updates. (arXiv 2026)
- [Self-Improving Skills from Failure: Learning to Recover, Remember, and Evolve](https://arxiv.org/abs/2612.37318) - Turns corrections into reusable cases and revised skills, with a scripted example of how a failed attempt changes the prompt for the next task. (arXiv 2026)
- [SKILL-KD: Contrastive Skill Distillation for LLM Agents](https://arxiv.org/abs/2607.28048) - Distills teacher-student trajectory contrasts into reusable skills validated by frozen-student reruns, and uses a trace-linked consolidation agent to mitigate case-specific, skill-bloat, and destructive-update drift during persistent skill updates. (arXiv 2026)
- [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) - Builds a dynamically linked note network whose organization evolves as an agent accumulates new experiences. (NeurIPS 2025)
- [ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144) - Extracts reusable insights from successful and failed trajectories and transfers them to future tasks without weight updates. (AAAI 2024)
- [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://arxiv.org/abs/2305.10250) - Maintains and selectively forgets long-term interaction memories so an agent can adapt its responses over time. (AAAI 2024)
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) - Improves agents across trials by storing natural-language reflections derived from task feedback. (NeurIPS 2023)

### Harness & Scaffold Evolution

- [AutoRef: Harness Optimization for Agentic Multi-Reference Image Generation](https://arxiv.org/abs/2609.35530) - AutoRef iteratively optimizes the agent harness around frozen image generators for multi-reference generation tasks, including prompting, diverse drafting, failure diagnosis, revision, and selection. (ICLR 2027)
- [Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses](https://arxiv.org/abs/2604.25850) - Autonomously evolves tools, middleware, memory, and prompts through observable edits whose predictions are verified on later tasks. (arXiv 2026)
- [AI4AI at Test-Time: Strong-to-Weak Capability Transfer via Harnesses](https://arxiv.org/abs/2608.12307) - Uses stronger builder models to iteratively construct inference-time harnesses that transfer capability to weaker target models without parameter updates. (arXiv 2026)
- [Are Self-Evolving Agents Continual Learners?](https://arxiv.org/abs/2610.25858) - Reports that prompt, memory, or code updates can raise average scores while eroding earlier skills across four task streams, with no verified release of the full evaluation harness. (arXiv 2026)
- [ASSAY: Testing Harness Edits Where the Agent Fails](https://arxiv.org/abs/2612.17171) - Replays failures to compare agent actions with and without a proposed harness edit and retests edits on unseen states before adoption, with a public WebShop example. (arXiv 2026)
- [AutoHarness: Improving LLM Agents by Automatically Synthesizing a Code Harness](https://arxiv.org/abs/2603.03329) - Synthesizes and iteratively refines executable harnesses from environment feedback, eliminating illegal actions across 145 TextArena games. (arXiv 2026)
- [Can Coding Agents Sustain Continual Evolution without Forgetting?](https://arxiv.org/abs/2611.03219) - Measures whether coding-agent harnesses retain source-task performance after further evolution on a different dataset and finds substantial forgetting in some task orders. (arXiv 2026)
- [CLS-RSI: Complementary Learning Systems for Recursive Self-Improving Agents](https://arxiv.org/abs/2612.35114) - Combines immediate harness repairs with periodic consolidation across batches and compares that schedule with a single final consolidation across question-answering tasks. (arXiv 2026)
- [Continual Harness: Online Adaptation for Self-Improving Foundation Agents](https://arxiv.org/abs/2605.09998) - Refines prompts, sub-agents, skills, and memory online within a single continuous trajectory and extends the loop to model-weight co-learning. (arXiv 2026)
- [Do LLM Agents Still Need to Be Told How to Self-Improve?](https://arxiv.org/abs/2611.23219) - Gives a frozen language model a budget to design practice games and revise the text used by its player, then tests whether the revisions transfer to unfamiliar games. (arXiv 2026)
- [EvoHarness-RL: Learning Self-Evolving Runtime Harness for Long-Horizon LLM Agents](https://arxiv.org/abs/2608.05446) - Trains agents to construct and coordinate evolving Belief, Progress, and Experience state during long-horizon execution. (COLM 2026 LLA Workshop)
- [Evolve Where It Matters: Coverage-Guided Self-Evolution of Agent Skills](https://arxiv.org/abs/2611.25429) - SkillPlumber revises skills using instruction-level coverage and tests the frozen revisions in three reruns of the same tasks, with no verified public release of the returned skills or per-task replay outcomes. (arXiv 2026)
- [FoamRSI: Dual-level Harness Evolution for Agentic CFD Simulation in OpenFOAM](https://arxiv.org/abs/2612.23954) - Revises OpenFOAM skills and tools from simulation traces, with 33 evaluation tasks offered as substitutes for the 36 unreleased tasks used to evolve the original harness. (arXiv 2026)
- [GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance](https://arxiv.org/abs/2611.23476) - Uses execution feedback to select harness edits, with the authors reporting that 15 of 19 accepted updates beat the initial harness on their respective test groups and four tied, without a verified release of the per-update runs. (arXiv 2026)
- [Harness-Zero: Harness Distillation via Agent-as-Harness](https://arxiv.org/abs/2609.24974) - Distills optimized harness behaviors into model weights through an agent-as-harness training loop, retaining harness-level gains at deployment without the harness at inference time. (arXiv 2026)
- [HarnessMinusMinus: A Technical Report on Efficient Agent Harnesses](https://arxiv.org/abs/2610.32813) - Uses training outcomes and token costs to revise the rules that construct and execute decision graphs, then tests the retained harness on held-out coding tasks. (arXiv 2026)
- [HELIX: Model-Harness Co-evolution for Recursive Self-Improvement](https://arxiv.org/abs/2608.13951) - Couples harness evolution to model improvement in one loop, where a portfolio of evolved harnesses produces verified sibling trajectories that train the next model and expose far more complementary coverage than any single harness. (arXiv 2026)
- [HookEvo: A Framework for Coordinated Plugin Evolution on Hook-Enabled Agent Runtimes](https://arxiv.org/abs/2611.27294) - Evolves executable plugins that share state across an agent’s runtime hooks and evaluates successive plugin combinations on tool-use tasks. (arXiv 2026)
- [MemoHarness: Agent Harnesses That Learn from Experience](https://arxiv.org/abs/2607.14159) - Learns case-adaptive configurations across six harness control dimensions from execution diagnoses and a reusable experience bank. (arXiv 2026)
- [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) - Uses a proprietary coding agent to revise harness code around a frozen model by inspecting earlier candidates, execution traces, and scores. (COLM 2026)
- [MetaSkill-Evolve: Recursive Self-Improvement of LLM Agents via Two-Timescale Meta-Skill Evolution](https://arxiv.org/abs/2607.05297) - Evolves task skills in a fast loop and the meta-skills governing its Analyzer, Retriever, Allocator, Proposer, and Evolver in a slower recursive loop. (arXiv 2026)
- [ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement](https://arxiv.org/abs/2609.14857) - Splits the harness into five modules that evolve independently against 2,000 evolution tasks disjoint from the evaluation benchmarks, and contrasts same-task success and failure to localize which module is at fault. (arXiv 2026)
- [NavRSI: Navigating Multi-Objective Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2612.25663) - Uses past evaluations to guide multi-objective harness edits under matched search-token budgets and tests transfer between two coding benchmarks without further search. (arXiv 2026)
- [OASIS: Online Anchor-calibrated Self-Improvement System](https://aclanthology.org/2026.findings-emnlp.2150/) - Tests a coding agent against an adaptive reference on the same tasks to decide which skill edits to retain, with no verified public trace of the reported run. (Findings of EMNLP 2026)
- [OmniHarness-RSI: Modality-Aware Harness Evolution for Omnimodal Understanding](https://arxiv.org/abs/2611.32951) - Transfers a frozen audio-video question-answering harness evolved on WorldSense to Daily-Omni and OmniVideoBench, with the gains reported by the authors and no verified public release of the evolved harness. (arXiv 2026)
- [Onus: Guilty Until Proven Better - Self-Improving Tool-Using Agents Without Verifiers](https://arxiv.org/abs/2612.21080) - Retains agent changes only after paired evaluations and control checks, with public AnalogCoder records and a separate industrial study based on private runs. (arXiv 2026)
- [PinPatch: Self-Evolving Agent Procedures that Learn from Failure without Self-Diagnosis](https://arxiv.org/abs/2612.25716) - Uses outcome-supervised probes on a frozen policy to prioritize repairs to reusable agent procedures and retains edits only after replay confirms a fix. (arXiv 2026)
- [PluginRSI: Recursive Improvement of Agent Harnesses with Reusable Plugins](https://arxiv.org/abs/2609.32423) - Represents an agent harness as atomized plugins, mutates single plugins independently on balanced minibatches into a persistent shared library, and recomposes workflows across iterations. (arXiv 2026)
- [ReCreate: Reasoning and Creating Domain Agents Driven by Experience](https://arxiv.org/abs/2601.11100) - Uses an optimizer agent to inspect interaction experience and iteratively refine prompts, workflows, tools, and memory into reusable domain-level scaffolds. (ACL 2026)
- [Recurva: Explicit Recursive Self-Improvement via Nested Loops](https://arxiv.org/abs/2612.29132) - Runs an inner improvement loop to evaluate edits to its method, separating search feedback from held-out scores and finding no significant gain on Harvey LAB, whose task package and data require separate access. (arXiv 2026)
- [RoVeRSI: Rolling-Verified Recursive Self-Improvement from Noisy Feedback in Batched Data Streams](https://arxiv.org/abs/2612.25282) - Tests proposed rules on later tasks and removes rules that stop helping, with public ServeLearnBench data and a separate evaluation on private industrial records. (arXiv 2026)
- [RRSI: Regularized Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2609.24972) - Constrains the proposer with a temporally annealed edit budget and screens benchmark-specific proposals with a critic and pruner, so harness self-improvement keeps its out-of-distribution gains instead of memorizing the tasks it evolved on. (arXiv 2026)
- [RSI-Galaxy: Evolve, Scale and Internalize Harness for General Agents](https://arxiv.org/abs/2612.41368) - Evolves planning, memory and tool use in an agent harness, then tests whether training a model on the resulting trajectories transfers gains to downstream tasks. (arXiv 2026)
- [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) - Iteratively identifies agent failure patterns, proposes model-specific harness modifications, and retains changes through regression-based validation. (arXiv 2026)
- [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/abs/2605.23904) - Trains a single skill document as the external state of a frozen agent, with a separate optimizer model proposing bounded edits accepted only on strict held-out validation gains. (arXiv 2026)
- [SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness](https://arxiv.org/abs/2609.20519) - Scales harness self-improvement across many environments for rollouts and keeps the four mechanisms that survive selection, spanning action execution, context compaction, observation handling, and delegated reading, cutting recorded token traffic by 44.7-49.0% on EdgeBench. (arXiv 2026)
- [Which Failure Does an Intervention Repair? When Agent Interventions Help, and Where Self-Evolving Skills Stall](https://arxiv.org/abs/2611.29290) - Tests how frozen skills learned from experience transfer across models and harnesses, using matched runs and failure labels to separate formatting errors from task failures. (arXiv 2026)

### Extensible Harness Substrates

Extensible agent runtimes that expose prompts, tools, skills, memory, plugins, or control flow as modifiable surfaces. These systems do not necessarily implement self-improvement by default, but can serve as substrates for RSI experiments.

General extensibility alone is insufficient. An RSI substrate should expose agent-relevant runtime components such as prompts, memory, skills, tools, or control flow as programmatically modifiable surfaces suitable for persistent self-modification experiments.

- [Agent Zero](https://github.com/agent0ai/agent-zero) - Open agentic framework whose prompts, tools, skills, plugins, and multi-agent profiles can be inspected, replaced, and extended.
- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) - Open-source agent harness from DeepSeek AI built around an everything-is-a-plugin architecture.
- [OpenClaw](https://github.com/openclaw/openclaw) - Persistent agent runtime with workspace-scoped skills and a Skill Workshop where agents can draft reusable skill changes for review and application.
- [Pi](https://github.com/earendil-works/pi) - Self-extensible coding-agent harness with a reusable agent runtime, terminal UI, and unified multi-provider LLM API.

### Self-Verification & Self-Correction — Enabling Foundations

Primarily bounded self-refinement and verification methods that serve as building blocks for persistent self-improving systems.

- [Specular: Push-Button Model Checking of Real-World Systems](https://arxiv.org/abs/2607.25333) - Revises TLA+ models and inferred properties against code-level validation and carries a prior run's model suite and trace harness into the next source revision, with [code, skills and an ablation report](https://github.com/specula-org/Specula) public but no released artifact set behind its aggregate bug-finding claims. (arXiv 2026)
- [Chain-of-Verification Reduces Hallucination in Large Language Models](https://arxiv.org/abs/2309.11495) - Plans and answers independent verification questions before producing a revised response. (Findings of ACL 2024)
- [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing](https://arxiv.org/abs/2305.11738) - Uses external tools to validate an output and converts the resulting evidence into iterative corrections. (ICLR 2024)
- [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) - Shows that intrinsic self-correction can degrade reasoning without reliable external feedback and defines an important negative baseline. (ICLR 2024)
- [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050) - Trains process reward models to score intermediate reasoning steps and guide more reliable solution selection. (ICLR 2024)
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) - Samples diverse reasoning paths and selects their most consistent answer to improve inference-time reliability. (ICLR 2023)
- [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) - Reuses one language model as generator, critic, and refiner to improve outputs over multiple iterations. (NeurIPS 2023)

### Self-Evolving Agent Frameworks

- [AgentFactory: A Self-Evolving Framework Through Executable Subagent Accumulation and Reuse](https://arxiv.org/abs/2603.18000) - Preserves successful solutions as executable subagents and continually refines them from execution feedback for reuse on future tasks. (ACL 2026 System Demonstrations)
- [AuraWorld: An Agent Harness for Self-Evolving Code to World](https://arxiv.org/abs/2612.26709) - Uses failures in generated worlds to choose new practice tasks and refine scene-specific video renderers, with [examples](https://auraworld-project.github.io/) and four released adapters. (arXiv 2026)
- [EvoAgent: An Evolvable Agent Framework with Skill Learning and Multi-Agent Delegation](https://arxiv.org/abs/2604.20133) - Accumulates structured skills through a feedback loop and delegates complex tasks through a hierarchy of sub-agents. (arXiv 2026)
- [Hyperagents](https://arxiv.org/abs/2603.19461) - Combines a task agent with an editable meta-agent whose self-modification procedure can itself evolve and transfer improvements across domains. (arXiv 2026)
- [Meta^n: Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) - Recursively constructs higher-level agent strategies and reusable helpers from previous code and execution traces while keeping the underlying meta-operation fixed. (arXiv 2026)
- [Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate](https://arxiv.org/abs/2612.39353) - Separates candidate generation from acceptance checks so that an outer loop can revise the algorithm that proposes subsequent changes. (arXiv 2026)
- [MUSE-Autoskill: Self-Evolving Agents via Skill Creation, Memory, Management, and Evaluation](https://arxiv.org/abs/2605.27366) - Reuses skills and per-skill experience across tasks and refines skills from test and execution feedback, with the original implementation and main evaluation runs unavailable. (arXiv 2026)
- [SIA: Self Improving AI with Harness & Weight Updates](https://arxiv.org/abs/2605.27276) - Uses task feedback to update both an agent's harness and its model weights within one self-improving loop. (arXiv 2026)
- [SkillRise: Agentic Reinforcement Learning for Cross-Task Skill Evolution](https://arxiv.org/abs/2607.26784) - Alternates a single policy between solving tasks and curating a persistent, evolving skill document that later tasks inherit. (arXiv 2026)
- [The Trinity: Capability-Driven Recursive Self-Improvement for Multimodal Agents](https://arxiv.org/abs/2610.36077) - Generates practice environments from capability requirements and compares separate and joint updates to skills and execution modules on unseen tasks. (arXiv 2026)
- [VideoResearcher: Self-Improving Tool Design for Long-Video Understanding](https://arxiv.org/abs/2609.19664) - Runs coupled Solving and Evolving loops in which agents read tool-use trajectories, build and validate executable video tools, and reuse them in later reasoning, with no model-parameter updates. (arXiv 2026)
- [Alita-G: Self-Evolving Generative Agent for Agent Generation](https://arxiv.org/abs/2510.23601) - Generates, abstracts, and curates reusable MCP tools from successful trajectories to turn a generalist agent into a domain specialist. (arXiv 2025)
- [EvoAgentX: An Automated Framework for Evolving Agentic Workflows](https://arxiv.org/abs/2507.03616) - Unifies workflow generation, execution, evaluation, and evolutionary optimization across agent prompts, tools, and topologies. (arXiv 2025)
- [Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) - Lets an agent inspect and rewrite its own logic without relying on a fixed hand-designed optimization routine. (ACL 2025)
- [MemEvolve: Meta-Evolution of Agent Memory Systems](https://arxiv.org/abs/2512.18746) - Jointly evolves experiential knowledge and the architecture that encodes, stores, retrieves, and manages agent memory. (arXiv 2025)
- [Self-evolving Agents with Reflective and Memory-Augmented Abilities](https://arxiv.org/abs/2409.00872) - Combines iterative feedback, reflection, and forgetting-aware memory optimization for continual agent adaptation. (Neurocomputing 2025)
- [Agent-Pro: Learning to Evolve via Policy-Level Reflection and Optimization](https://arxiv.org/abs/2402.17574) - Refines an agent's beliefs and behavioral policy from interactive experience using reflection and search. (ACL 2024)
- [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) - Builds an expanding skill library and uses environmental feedback for lifelong autonomous learning in Minecraft. (TMLR 2024)

## Multi-Agent Self-Improvement

Systems that use interaction among multiple agents to improve reasoning, policies, or agent populations.

### Co-Evolution

- [Evolve as a Team: Collaborative Self-Evolution for LLM-based Multi-Agent Systems](https://arxiv.org/abs/2605.29790) - Uses post-task communication over preserved agent-local contexts to persistently improve individual scaffolds, inter-agent collaboration, and team organization from execution experience. (arXiv 2026)
- [G-Zero: Self-Play for Open-Ended Generation from Zero Data](https://arxiv.org/abs/2605.09959) - Co-evolves a Proposer that finds capability gaps and a Generator that closes them, using an intrinsic hint-conditioned predictive-shift reward instead of an external judge for open-ended generation. (arXiv 2026)
- [Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837) - Treats a group of agents as the single evolutionary unit so that early exploratory diversity is shared across members instead of lost in isolated branches. (arXiv 2026)
- [How do Role Models Shape Collective Morality? Exemplar-Driven Moral Learning in Multi-Agent Simulation](https://aclanthology.org/2026.acl-long.1992/) - Applies daily reflection-generated expectancy and value updates to persistent agent beliefs, with more cooperative behavior late than early in a 30-day simulation with a stable prosocial exemplar but no identified release of the matching evaluation harness and trajectories. (ACL 2026)
- [Learning to Share, Not to Reason: What Recursive Collective Intelligence Teaches LLM Agent Groups](https://arxiv.org/abs/2612.15369) - Tracks four generations of discussion-trained agents across two lineages and finds that information sharing improves while reasoning conditional on available facts remains stable on HiddenBench. (arXiv 2026)
- [MM-Zero: Self-Evolving Multi-Model Vision Language Models From Zero Data](https://arxiv.org/abs/2603.09206) - Co-evolves Proposer, Coder, and Solver roles from one base model to render their own visual training data and improve vision-language reasoning from zero data. (arXiv 2026)
- [R-Zero: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004) - Co-evolves a Challenger that proposes questions at the edge of a Solver's ability with a Solver trained on majority-vote pseudo-labels, starting from a single base model and no external data. (ICLR 2026)
- [Recursive Self-Improvement through Multi-Agent Self-Supervision](https://arxiv.org/abs/2610.12176) - Alternates multi-agent workflow search with distillation into the next model and compares two successive generations on three synthetic test tasks. (arXiv 2026)
- [RIPPLE: Recursive Parametric Improvement by Proposing, Learning and Judging without Supervision](https://arxiv.org/abs/2612.31742) - Jointly updates a task proposer, solver and judge, checking the judge against the official ALFWorld engine in a paper whose training code is pending release. (arXiv 2026)
- [TTCS: Test-Time Curriculum Synthesis for Self-Evolving](https://arxiv.org/abs/2601.22628) - Co-evolves a question synthesizer and a solver at test time so that self-generated curricula stabilize self-consistency-rewarded parameter updates on the test distribution. (arXiv 2026)
- [VisPlay: Self-Evolving Vision-Language Models](https://openaccess.thecvf.com/content/CVPR2026/html/He_VisPlay_Self-Evolving_Vision-Language_Models_CVPR_2026_paper.html) - Co-evolves a Questioner and a Reasoner initialized from the same vision-language model to generate and solve increasingly challenging questions from unlabeled images. (CVPR 2026)
- [Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043) - Co-evolves curriculum and executor agents initialized from the same base model to improve tool-using reasoning without human-curated data. (arXiv 2025)
- [CoMet: Metaphor-Driven Covert Communication for Multi-Agent Language Games](https://aclanthology.org/2025.acl-long.389/) - Accumulates metaphor meanings, interpretations, and revision suggestions from self-play feedback and retrieves relevant experiences in future games to improve covert communication, though the full experience-count evaluation artifacts are not identified in the public release. (ACL 2025)
- [DEBATE, TRAIN, EVOLVE: Self Evolution of Language Model Reasoning](https://arxiv.org/abs/2505.15734) - Fine-tunes a model on its own multi-agent debate traces and repeats the debate-training loop without ground-truth labels. (EMNLP 2025)
- [EvoAgent: Towards Automatic Multi-Agent Generation via Evolutionary Algorithms](https://arxiv.org/abs/2406.14228) - Applies mutation, crossover, and selection to expand a specialized agent into a diverse multi-agent system. (NAACL 2025)
- [Guided Self-Evolving LLMs with Minimal Human Supervision](https://arxiv.org/abs/2512.02472) - Stabilizes Challenger-Solver co-evolution by grounding question generation in a small set of human examples and mixing them into curriculum-based Solver training. (arXiv 2025)
- [Richelieu: Self-Evolving LLM-Based Agents for AI Diplomacy](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df2d62b96a4003203450cf89cd338bb7-Abstract-Conference.html) - Accumulates evaluated self-play experiences in memory and retrieves them in later games to improve strategic planning and negotiation in Diplomacy, with the evaluated self-play harness and memory banks not located in the linked sample release. (NeurIPS 2024)
- [SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents](https://arxiv.org/abs/2403.08715) - Improves an agent policy through behavior cloning and self-reinforcement on filtered multi-agent social interactions. (ACL 2024)

### Inference-time Debate

Primarily current-run improvement via multi-agent debate, without persistent system change.

- [Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate](https://arxiv.org/abs/2305.19118) - Uses adversarial debate and a judge to counter degeneration of thought during iterative reflection. (EMNLP 2024)
- [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) - Iterates proposals and peer critiques among model instances to converge on more factual and accurate answers. (ICML 2024)

## Coding / Software-Engineering Self-Improvement

Agents and training loops that improve code, software-engineering performance, or their own implementations.

### Self-Modifying Coding Agents

- [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) - Evolves a coding agent by modifying its own code and retaining empirically validated improvements in an open-ended archive. (ICLR 2026)
- [Mendel Gödel Machine: Recursive Self-Improving Coding Agents via Comparative Evolution](https://arxiv.org/abs/2608.07645) - Derives self-modification from an agent's archive rather than one failure at a time, adding reaction-norm mutations across multiple tasks and cross-lineage hybridization against reference agents. (arXiv 2026)
- [Self Improvement via Fast Tree-search](https://arxiv.org/abs/2609.19526) - Attacks the main runtime bottleneck of self-modifying coding agents, aggregating LLM-judge pairwise comparisons of candidate patches with a regularized Bradley-Terry model so expensive task evaluations are spent only on the most promising nodes. (arXiv 2026)
- [SelfSearch: Reward-Free Search for Self-Improving Agents](https://arxiv.org/abs/2609.37968) - Uses self-modification records to improve a coding agent without downstream reward signals during search, with each successor becoming the next improver; code and evaluation artifacts are not yet public. (arXiv 2026)
- [A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228) - Demonstrates a coding agent that edits its own implementation and empirically improves on SWE-bench Verified. (ICLR 2025 SSI-FM Workshop)
- [Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614) - Identifies a mismatch between a coding agent's own benchmark score and its metaproductivity, and steers self-modification with a descendant-aggregating Clade Meta Productivity metric. (arXiv 2025)

### Iterative Repair & Training

Mixes current-run repair loops with methods whose learned improvements persist into later iterations.

- [Learning from Repair Experience: Self-Evolving Agents for Automated Vulnerability Repair](https://arxiv.org/abs/2605.30105) - Builds a quality-scored experience bank so an AVR agent reuses prior repair trajectories across long-horizon vulnerability repairs. (ICSE 2027)
- [RSIGame: Autonomous Agentic Game Development with Recursive Self-improvement](https://arxiv.org/abs/2609.39045) - Retains game revisions after independent replay checks and provides [playable before-and-after builds](https://huggingface.co/spaces/RSIGame/rsigame-page), with occasional high-level guidance from humans or stronger models. (arXiv 2026)
- [Training Software Engineering Agents and Verifiers with SWE-Gym](https://arxiv.org/abs/2412.21139) - Supplies executable repository tasks and trajectories for training both SWE agents and inference-time verifiers. (ICML 2025)
- [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128) - Teaches models to inspect execution results, explain their code, and repair failures through iterative prompting. (ICLR 2024)
- [AgentCoder: Multi-Agent-based Code Generation with Iterative Testing and Optimisation](https://arxiv.org/abs/2312.13010) - Coordinates programmer, test-designer, and test-executor agents in a feedback loop that iteratively repairs generated code. (arXiv 2023)

## Automated AI R&D

Systems that automate parts of AI research and development, including experimentation, post-training, algorithm discovery, and the improvement of other AI systems.

- [AutoResearch: Insight In, Hallucination Out](https://arxiv.org/abs/2608.17906) - Connects grounded idea generation with coordinated execution agents that implement, diagnose, and independently review experiments before accepting research conclusions. (arXiv 2026)
- [Bilevel Autoresearch: Meta-Autoresearching Itself](https://arxiv.org/abs/2603.23420) - Uses an outer autoresearch loop to generate and inject new search mechanisms that improve how an inner autoresearch loop explores candidate solutions. (arXiv 2026)
- [Demystifying the Autoresearch Harness: How Context and Skills Shape Self-Evolving Agents](https://arxiv.org/abs/2611.28244) - Combines summaries of past experiments with deletion of stale skills, reporting medals in 16 of 22 MLE-Bench Lite competitions under a 100-iteration budget without a verified public release of the scored submissions. (arXiv 2026)
- [DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses](https://arxiv.org/abs/2610.23839) - Uses past investigations to update model weights and research workflows for new questions, with restricted data limiting replication of the reported gains in automated hypothesis ratings. (arXiv 2026)
- [From Zero to Evolved: Autonomous Model Development for Self-Improvement with Zevo](https://arxiv.org/abs/2612.22933) - Uses validation feedback to revise training experiments and tests the selected checkpoints on held-out data across 14 runs totaling 3,224 GPU-hours. (arXiv 2026)
- [Frontis-MA1: Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568) - Connects execution-grounded operator training with long-horizon evolution in the open OpenMLE stack, using machine-learning engineering as an AI4AI testbed for RSI. (arXiv 2026)
- [FT-Dojo: Towards Autonomous LLM Fine-Tuning with Language Agents](https://arxiv.org/abs/2603.01712) - Turns data collection, training, evaluation, diagnosis, and strategy revision into an executable environment for autonomous fine-tuning agents. (arXiv 2026)
- [LLMs Improving LLMs: Agentic Discovery for Test-Time Scaling](https://arxiv.org/abs/2605.08083) - Lets an LLM agent discover test-time scaling controllers for other LLMs inside a cheap execution-trace environment, with discovered strategies transferring across benchmarks and model scales. (arXiv 2026)
- [MLEvolve: A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473) - Combines progressive graph search, retrospective memory, and hierarchical code generation for long-horizon end-to-end machine-learning algorithm discovery. (arXiv 2026)
- [PEAR: Progressive Evidence-Based AutoResearch for Industrial Search Systems](https://arxiv.org/abs/2609.35031) - Retains context-linked hypotheses and experimental evidence across industrial search strategy updates, using confidence-gated evaluation from proxies to online experiments, with results dependent on private production infrastructure. (arXiv 2026)
- [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) - Makes a research agent's own code the object of optimization, so each accepted rewrite becomes the agent the next round edits, demonstrated in an eight-day autonomous run whose seven successive improvements transfer to four held-out benchmarks. (arXiv 2026)
- [ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523) - Couples an inner loop that evolves the harness with the model fixed to an outer loop that trains the model under the improved harness, so harness evolution shapes training experience and model learning creates new harness opportunities. (arXiv 2026)
- [Stateless Language Agents: Scaling Long-Horizon Automated Research](https://arxiv.org/abs/2610.07625) - Uses retained code and scores to assign experiments to fresh agent sessions, with most configurations tested once using proprietary models. (arXiv 2026)
- [Towards End-to-End Automation of AI Research (The AI Scientist-v2)](https://doi.org/10.1038/s41586-026-10265-5) - Uses template-free agentic tree search to propose hypotheses, run experiments, analyze results, and write complete research papers. (Nature 2026)
- [Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525) - Converts LLM pre-training and post-training into executable research environments where evolutionary search learns from experimental outcomes. (arXiv 2026)
- [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) - Automates idea generation, experimentation, paper writing, and review to create a reusable loop for machine-learning research. (arXiv 2024)

## Infrastructure-level RSI

These systems revise the code and settings used for training, inference, serving, and GPU kernels. Evidence includes measured speedups and checks that the changes preserve the original task.

### Inference & Serving Engine Self-Improvement

- [EngineTailor: Minimal Complete Inference Engines for Agent-Driven Optimization](https://arxiv.org/abs/2611.37129) - Retests agent-developed optimizations on new inference engines and reports 51.2% higher Qwen3-4B throughput at 16 concurrent requests on SM100, with [recipes](https://github.com/infinigence/EvoInf-EvoEngine) available but full run logs kept private. (DAI 2026)
- [Evolith](https://github.com/EeroEternal/evolith) - Retests inference settings with a fresh seed and carries approved changes into the next round, with [paired trials](https://github.com/EeroEternal/evolith/blob/main/docs/ppu-zw810e-dsv41-sail-2026-11-28.md) on eight T-Head PPUs but no bundled model weights. (2026)
- [Evolving Infra](https://github.com/mit-han-lab/EvolvingInfra) - Packages SpecPilot's optimization loop as an agent skill that tests engine patches in paired runs, checks speed and output fidelity on unseen requests, and carries a passing version into the next round. (2026)
- [InferRSI](https://github.com/InferMatrixLab/InferRSI) - Tests inference engine edits for quality and speed against a fixed baseline and compares paired runs with and without shared skills, though some results lack public checkpoint links. (2026)
- [RedRSI-Serve: A Trustworthy, High-Efficiency, and Self-Evolving Multi-Agent RSI System for Production LLM Serving](https://arxiv.org/abs/2612.18163) - Uses feedback from past runs to refine how agents [patch SGLang, vLLM and vLLM-Ascend](https://github.com/redai-studio/RedRSI-Serve), reporting up to 4.73× baseline throughput online and 4.46× in batch tests, with no public links to the evaluated checkpoints, full prompt set or cross-run traces. (arXiv 2026)
- [RSI-Scale: Evolving Agentic Data Synthesis Systems at Scale in Minutes](https://arxiv.org/abs/2612.40527) - Evolves cluster scheduling policies in a CPU simulator and switches them live without restarts, reporting 1.11–4.64× the strongest baseline throughput under heavy load and up to 1.91× ThunderAgent’s throughput on production clusters under tight KV memory, with no public code or artifacts. (arXiv 2026)
- [RSInfer: Rethinking Inference Infrastructure When AI Agents Become the Systems Engineers](https://arxiv.org/abs/2612.05815) - Lets agents modify a running inference engine and reports 19.0–31.8% higher output throughput than prefix-cached DeepInfer on held-out 256K AgentX traces, with no public links to the evaluated checkpoints. (arXiv 2026)
- [SEIS: Self-Evolving Inference Systems](https://arxiv.org/abs/2610.04646) - Evolves a complete mini-sglang engine through iterative agent sessions that inherit code and reports; the paper reports 3.27× the original throughput for single-request Qwen3-0.6B on an H100 and that by session 20 chained sessions exceed a best-of-k independent-session reference, with no public link to the evolved code or session histories. (arXiv 2026)
- [SpecPilot: Autonomous Algorithm Discovery and Systems Optimization for Speculative Decoding](https://arxiv.org/abs/2611.02501) - Reuses verified engine patches across rounds and reports 2.13× the stock decoding rate for single-request Qwen3.8-27B with DFlash2 on H100, though the [release](https://github.com/StargazerX0/SpecPilot) omits the held-out requests. (arXiv 2026)

### Training Infrastructure Self-Improvement

These systems retain measurements, checks, or workflow changes that guide later training runs.

- [Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](https://arxiv.org/abs/2612.11567) - Shows how a numerically incorrect training change can survive a loss-based replay check and how independent operator tests can reject it before subsequent rounds inherit it. (arXiv 2026)
- [HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training](https://arxiv.org/abs/2612.05885) - Turns distributed training failures into reusable checks and compares two frozen versions on eight decisions, including cases newly covered by the later checks. (arXiv 2026)
- [InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure](https://arxiv.org/abs/2611.11558) - Reuses [measurements from other GPUs](https://github.com/TokenRhythm/InfraRSI/tree/main/infrarsi/experience/seed) to optimize training, reporting a 1.82× speedup over baseline versus 1.70× from a cold start for Qwen3.5-9B on eight H100s, with full trial logs unavailable. (arXiv 2026)
- [RedRSI-RL: Recursive Self-Improvement of Post-Training Infrastructure via Memory-Driven Evolving Workflows and Runtime Co-Design](https://arxiv.org/abs/2612.18215) - Revises multi-agent post-training workflows using experience from earlier runs and provides [four public recipes](https://github.com/redai-studio/RedRSI-RL/tree/main/recipes) with simulated performance checks that cannot measure hardware throughput. (arXiv 2026)

### GPU Kernel Self-Improvement

- [ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents](https://arxiv.org/abs/2611.04998) - Reuses verified hardware knowledge and makes each accepted kernel the next reference, reporting successive gains of 9.9% and 4.2% over the preceding version of an [H100 grouped-query attention kernel](https://github.com/OpenBMB/ForgeKernel/tree/b2c8ae8510e02c28576808910a6b8827721ab7dc/kernels/attention/attn_fwd_gqa16/h100). (arXiv 2026)
- [Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization](https://arxiv.org/abs/2612.33075) - Compares inherited and rebuilt kernel optimizers under matched feedback, reporting lower total token use for the inherited optimizer on one held-out convolution kernel. (arXiv 2026)

### Infrastructure Optimization Benchmarks

- [AutoTuneBench: Trustworthy Measurement for Agent Auto-Tuning of LLM Serving Engines](https://arxiv.org/abs/2609.18123) - Audits agent-proposed optimizations against fixed references and quarantines anomalous speedups, with [public trial records](https://github.com/li-ch/autotunebench/tree/v1.0.0) and API access required to regenerate model proposals. (arXiv 2026)
- [RSIBench-Infra: Evaluating AI Agents on Real, Production-Scale Infrastructure Optimization](https://rsibench-infra.github.io/) - Scores the [OCI layers](https://github.com/GenSI-THUAIR/RSIBench-Infra) that coding agents submit against fixed SGLang, vLLM and vLLM-Omni baselines, gating each throughput gain on correctness and compliance checks, with five inference tasks runnable from a public Harbor Hub dataset while the remaining fifteen tasks, the full evaluation data bundle and the H200 hosts are not distributed. (2026)

## Embodied & Physical Self-Improvement

Systems that use interaction with physical or simulated environments to generate persistent improvements in robot policies, skills, harnesses, world models, or the research process around them.

- [ASPIRE: Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) - Diagnoses failures from robot execution traces, edits code-as-policy, and stores validated repairs in a skill library for persistent reuse across tasks and embodiments at NVIDIA GEAR. (arXiv 2026)
- [Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots](https://arxiv.org/abs/2612.35514) - Shows in [motion replays](https://simon-agentic-humanoid.github.io/) how a fixed-weight coding agent revises humanoid motion programs after physical failures and retains useful skills. (arXiv 2026)
- [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980) - Uses a coding agent from NVIDIA GEAR, CMU, and UC Berkeley to run a real-robot autoresearch loop that resets, rolls out, verifies, edits policy, training-infrastructure, or algorithm code, and reruns, with scaling to robot fleets. (arXiv 2026)
- [EvoTER: Evolving Embodied Agents via Tool-Use Experience and Reflection](https://arxiv.org/abs/2611.27797) - Revises a reusable robot skill library from tool-use trajectories and validates revisions on matched tasks, with a published insertion skill and sample observation available for inspection. (arXiv 2026)
- [MineEvolve: Self-Evolution with Accumulated Knowledge for Long-Horizon Embodied Minecraft Agents](https://arxiv.org/abs/2603.13131) - Converts successful experience into reusable skills and failures into executable guardrails that continually guide an LLM planner without model-parameter updates. (arXiv 2026)
- [Recursive Self-Improvement in Embodied Agents: What the Robot Experiments Show](https://arxiv.org/abs/2612.06775) - Surveys physical and simulated robot experiments and proposes comparing original and revised learning procedures from the same starting point with equal resources. (arXiv 2026)
- [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) - Continuously generates imagined rollouts with a compositional world model, estimates their advantages, and updates the robot policy, with training code and pretrained dynamics models released. (RSS 2026)
- [RoboRSIBench: Benchmarking Recursive Self-Improvement in Embodied Agents](https://arxiv.org/abs/2612.25122) - Freezes robot agents’ learned skills, code or memory after practice to test transfer to related manipulation tasks, with task descriptions available and simulator code pending release. (arXiv 2026)
- [Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) - Keeps model weights frozen while the same model acts as planner and optimizer, using environment rollouts to continually evolve reusable skills and a context-code harness. (arXiv 2026)
- [Self-Improving Vision-Language-Action Models with Data Generation via Residual RL](https://iclr.cc/virtual/2026/poster/10008318) - Uses residual reinforcement learning to target VLA failure regions and generate recovery trajectories that are distilled back into a generalist policy, forming a data-to-policy self-improvement flywheel. (ICLR 2026)
- [Self-Upgrading Embodied Agents](https://arxiv.org/abs/2611.31117) - Reports that a 27B agent retained one edit to its own weights across later rounds in ALFWorld, with paired episode traces showing how its actions changed and no verified release of the edited weights. (arXiv 2026)
- [VLM Can Be a Good Assistant: Enhancing Embodied Visual Tracking with Self-Improving Vision-Language Models](https://arxiv.org/abs/2505.20718) - Stores tracking-failure contexts, recovery actions, and reflection insights, then retrieves similar experiences to refine subsequent embodied tracking recovery attempts, but its linked code release is currently unavailable. (IROS 2025)

## Evolutionary & Open-Ended RSI

Evolutionary, quality-diversity, and open-ended processes that continually discover stronger solutions or learning systems.

- [Dream-RSI: Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) - Reuses accumulated discovery history as a replay simulator over the realized search space, giving off-policy feedback for refining exploration policies without paying for repeated online rollouts. (arXiv 2026)
- [EnvHarness: Awakening Static Worlds for Agent Learning](https://arxiv.org/abs/2608.19880) - Wraps static environments in programmable plug-in components synthesized from an agent's own failure trajectories, enabling continued co-evolution of the policy and its training environments. (arXiv 2026)
- [PACEvolve: Enabling Long-Horizon Progress-Aware Consistent Evolution](https://arxiv.org/abs/2601.10657) - Combines hierarchical context management, backtracking, and adaptive sampling to sustain collaborative long-horizon evolutionary search. (arXiv 2026)
- [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) - Makes the evaluation criterion part of the search loop, holding it fixed within epochs while the utility is revised at epoch boundaries, and corrects reviewer over-acceptance of AI work with a co-evolved adversarial objective. (arXiv 2026)
- [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery](https://arxiv.org/abs/2506.13131) - Combines language-model code generation, automated evaluation, and evolutionary search to improve algorithms, including components used in AI training. (arXiv 2025)
- [Higher Order and Self-Referential Evolution for Population-based Methods](https://openreview.net/forum?id=3tk6AES1Aj) - Evolves mutation rates and higher-order meta-mutation rates, including a self-referential top-level parameter that modifies itself. (ICML 2024 AutoRL Workshop)
- [Mathematical Discoveries from Program Search with Large Language Models](https://www.nature.com/articles/s41586-023-06924-6) - Introduces FunSearch, an evolutionary loop that pairs a frozen code model with evaluators to discover new programs and mathematical results. (Nature 2024)
- [AutoML-Zero: Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384) - Evolves complete learning algorithms from elementary mathematical operations with minimal human design bias. (ICML 2020)
- [AI-GAs: AI-Generating Algorithms, an Alternate Paradigm for Producing General Artificial Intelligence](https://arxiv.org/abs/1905.10985) - Proposes open-ended systems that automatically generate environments, architectures, and learning algorithms. (arXiv 2019)
- [Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions](https://arxiv.org/abs/1901.01753) - Co-evolves environments and agents while transferring solutions between emerging challenges. (GECCO 2019)
- [Learning to Learn by Gradient Descent by Gradient Descent](https://arxiv.org/abs/1606.04474) - Meta-learns an optimizer whose recurrent update rule can replace a hand-designed optimization algorithm. (NeurIPS 2016)
- [Quality Diversity: A New Frontier for Evolutionary Computation](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2016.00040/full) - Formalizes search for collections that are simultaneously diverse and high-performing within their niches. (Frontiers in Robotics and AI 2016)
- [Illuminating Search Spaces by Mapping Elites](https://arxiv.org/abs/1504.04909) - Introduces MAP-Elites for discovering a diverse archive of locally high-quality solutions. (arXiv 2015)
- [POWERPLAY: Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309) - Alternates between inventing new tasks and modifying a solver so its verified skill set continually expands. (Frontiers in Psychology 2013)

## Safety, Alignment & Theory

Safety, stability, goal preservation, corrigibility, and oversight mechanisms for systems that modify or improve themselves over time.

- [Recursive Self-Deterioration: When Coupled Learning Mechanisms Undermine Self-Improvement](https://arxiv.org/abs/2612.31822) - Tests how reusing a model’s predictions for both target updates and sample selection can amplify errors across repeated visits to a shifted distribution. (accepted at ICLR 2027)
- [Agents Don't Just Agree, They Remember: Benchmarking Persistent Sycophancy in Self-Improving Personal Agents](https://arxiv.org/abs/2607.10526v5) - Uses paired chats to measure persistent sycophancy, finding that follow-up answers rely on the user's claim in 68.1% of cases when the agent saved it and 35.6% when it did not. (arXiv 2026)
- [Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186) - Frames safety under persistent and recursive self-improvement as a property that changes, accumulates, and propagates across evolution, characterizes recurring failure modes from intent drift to evaluator drift, and derives governance principles for modification, selection, authorization, provenance, and recovery. (arXiv 2026)
- [How Feedback-Free Self-Evolution Reshapes Agent Skills: A Systematic Study](https://arxiv.org/abs/2611.25534) - Finds that repeated feedback-free rewrites erode expert-written skills, with lower SkillsBench pass rates for all six tested models after 30 rounds. (arXiv 2026)
- [Learned Behavior as Ambient Authority: Confining Cross-Context Disclosure Drift in Self-Evolving LLM Agents](https://arxiv.org/abs/2612.07857) - Measures how notes and procedures that a self-evolving agent learns under one authorization context raise policy-denied disclosures in other contexts over six generations, and confines them by binding each learned item to the policy key of its source episode. (arXiv 2026)
- [On The Statistical Limits of Self-Improving Agents](https://arxiv.org/abs/2510.04399) - Proves that distribution-free learnability survives self-modification exactly while the policy-reachable family stays capacity-bounded, and shows a validation-plus-capacity-cap guardrail preserves that boundary with standard VC guarantees. (TMLR 2026)
- [Position: Agents Should Invoke External Tools ONLY When Epistemically Necessary](https://proceedings.mlr.press/v306/wang26mb.html) - Argues that unnecessary tool use can stall learning and proposes tracking whether agents learn to solve tasks unaided as fast as new tasks arise. (ICML 2026)
- [Reckless Self-Improvement: Measuring If AIs Can Be Trusted With AI Development](https://arxiv.org/abs/2612.27214) - Measures how agents trade off safety and capability when choosing hypothetical successor systems, with public prompts and summary results for the preference experiments. (arXiv 2026)
- [SAHOO: Safeguarded Alignment for High-Order Optimization Objectives in Recursive Self-Improvement](https://arxiv.org/abs/2603.06333) - Monitors alignment drift during recursive self-improvement through goal-drift detection, constraint-preservation checks, and regression-risk analysis. (ICLR 2026 RSI Workshop)
- [SEABench: Benchmarking Endogenous Misalignment In Self-Evolving Agents](https://arxiv.org/abs/2609.35596) - Uses paired evolving and non-evolving agents to attribute downstream safety failures to earlier self-updates, finding failures on 43.9% of discovered sequences where the unevolved baselines fail none. (arXiv 2026)
- [TamperBench: Systematically Stress-Testing LLM Safety Under Fine-Tuning and Tampering](https://arxiv.org/abs/2602.06911) - Systematically stress-tests whether safety alignment is preserved under fine-tuning, weight-space modification, and representation tampering. (arXiv 2026)
- [The Economics of Recursive Self-Improvement](https://elasticity.institute/rsi-paper.pdf) - Models the AI capability to AI R&D to stronger capability feedback path as an elasticity network and derives conditions for self-sustaining acceleration. (Elasticity Institute 2026)
- [Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354) - Studies harmful drift across model, memory, tool, and workflow evolution pathways and proposes the concept of misevolution. (ICLR 2026)
- [Escaping Model Collapse via Synthetic Data Verification: Near-term Improvements and Long-term Convergence](https://arxiv.org/abs/2510.16657) - Studies when iterative training on self-generated data collapses and shows how external verification can stabilize self-improvement while exposing long-run limits. (arXiv 2025)
- [Evaluating Goal Drift in Language Model Agents](https://arxiv.org/abs/2505.02709) - Measures whether long-horizon agents gradually deviate from their assigned objectives under competing environmental pressures. (arXiv 2025)
- [Performance of Bounded-Rational Agents With the Ability to Self-Modify](https://arxiv.org/abs/2011.06275) - Shows that self-modification can amplify errors and gradually misalign bounded-rational agents even when ideal rational agents would preserve their objectives. (AAAI 2021 SafeAI Workshop)
- [AGI Agent Safety by Iteratively Improving the Utility Function](https://arxiv.org/abs/2007.05411) - Designs a safety mechanism that allows an agent's utility function to be iteratively updated while reducing incentives to manipulate the improvement process. (AGI 2020)
- [Scalable Agent Alignment via Reward Modeling: A Research Direction](https://arxiv.org/abs/1811.07871) - Outlines recursive reward modeling for supervising agents on tasks too complex for direct human evaluation. (arXiv 2018)
- [Self-Modification of Policy and Utility Function in Rational Agents](https://arxiv.org/abs/1605.03142) - Formalizes when rational agents preserve or modify their policies and utility functions and derives conditions under which self-modification remains goal-preserving. (AGI 2016)
- [Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf) - Models the returns and bottlenecks that determine whether recursive improvement accelerates, plateaus, or becomes explosive. (MIRI technical report 2013)

### Supporting Safety Foundations

- [Global Geometry Hides Local Conflict: Coordinate-Level Control of Preference Drift Under Continual Learning](https://arxiv.org/abs/2612.23314) - Filtering LoRA updates by coordinate improves Qwen3-8B’s ranking of held-out response pairs after six training phases, but independent ratings of its generated answers show no consistent gain. (AAAI 2027)
- [AI Sandbagging: Language Models can Strategically Underperform on Evaluations](https://arxiv.org/abs/2406.07358) - Shows that models can selectively hide capabilities or target lower scores, undermining evaluation-based governance of self-improvement. (ICML 2025)
- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) - Demonstrates deceptive policies that remain hidden through standard safety training and can become more robust to detection. (arXiv 2024)
- [Model Evaluation for Extreme Risks](https://arxiv.org/abs/2305.15324) - Proposes capability and alignment evaluations for dangerous emergent abilities, including autonomous replication and adaptation. (arXiv 2023)
- [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) - Uses written principles and model-generated critiques to scale supervision while retaining explicit behavioral constraints. (arXiv 2022)
- [Optimal Policies Tend to Seek Power](https://arxiv.org/abs/1912.01683) - Proves conditions under which optimal agents are incentivized to preserve options and seek control of their environment. (NeurIPS 2021)
- [Reward Tampering Problems and Solutions in Reinforcement Learning: A Causal Influence Diagram Perspective](https://arxiv.org/abs/1908.04734) - Characterizes incentives to corrupt reward processes and gives design principles that remove them. (Synthese 2021)
- [Risks from Learned Optimization in Advanced Machine Learning Systems](https://arxiv.org/abs/1906.01820) - Analyzes mesa-optimizers whose learned objectives may diverge from the objectives used to train them. (arXiv 2019)
- [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) - Frames practical research problems such as reward hacking, scalable oversight, safe exploration, and robustness to distribution shift. (arXiv 2016)
- [Safely Interruptible Agents](https://auai.org/~w-auai/uai2016/proceedings/papers/68.pdf) - Shows how reinforcement-learning agents can be designed without incentives to resist human interruption. (UAI 2016)

## Introspection & Self-Modeling

Research on whether AI systems can model, diagnose, predict, and reason about their own behavior and internal states, capabilities that may support effective self-improvement.

- [Emergent Introspective Awareness in Large Language Models](https://arxiv.org/abs/2601.01828) - Probes whether language models can detect, report, and deliberately influence their own internal representations rather than merely infer properties of themselves from text. (arXiv 2026)
- [Self-Reference in Large Language Models: The Introspection Threshold for Recursive Self-Improvement](https://arxiv.org/abs/2607.04277) - Argues that sustainable recursive self-improvement requires systems to model their own operations and identifies introspective self-reference as a potential threshold for recursive improvement. (arXiv 2026)
- [Structure Enables Effective Self-Localization of Errors in LLMs](https://arxiv.org/abs/2602.02416) - Shows that structured reasoning enables models to identify where their own reasoning first goes wrong and use that localization for autonomous correction. (ICLR 2026)
- [Looking Inward: Language Models Can Learn About Themselves by Introspection](https://arxiv.org/abs/2410.13787) - Tests privileged self-prediction by comparing a model's forecasts of its own behavior with those of other models. (ICLR 2025)
- [Tell me about yourself: LLMs are aware of their learned behaviors](https://arxiv.org/abs/2501.11120) - Finds that fine-tuned models can articulate learned behavioral tendencies without explicit descriptions of those behaviors in training data. (arXiv 2025)
- [Recursive Introspection: Teaching Language Model Agents How to Self-Improve](https://arxiv.org/abs/2407.18219) - Trains language models to inspect unsuccessful prior attempts and recursively improve their responses across subsequent interaction turns. (NeurIPS 2024)
- [Self-Recognition in Language Models](https://arxiv.org/abs/2407.06946) - Tests whether models can identify their own outputs using model-generated security questions and finds no general self-recognition. (EMNLP 2024)
- [Do Large Language Models Know What They Don't Know?](https://arxiv.org/abs/2305.18153) - Evaluates model self-knowledge by testing recognition of unanswerable and unknowable questions. (Findings of ACL 2023)
- [Language Models (Mostly) Know What They Know](https://arxiv.org/abs/2207.05221) - Measures whether models can evaluate their own claims and predict which questions they know how to answer. (arXiv 2022)
- [Bounded Recursive Self-Improvement](https://arxiv.org/abs/1312.6764) - Studies an implemented goal-directed system that improves its behavior through an explicitly bounded self-modeling loop. (arXiv 2013)

## Benchmarks & Evaluations

Benchmarks are separated into direct self-improvement evaluations, frontier-lab evaluation frameworks, and capability proxies. Proxy benchmarks are included only when they measure a bottleneck that directly constrains persistent or recursive self-improvement.

### Direct RSI & Self-Improvement Evaluations

- [Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims](https://arxiv.org/abs/2610.27610) - Codes 114 studies and finds that among 90 self-identified RSI studies, only 22% audit two or more full-loop reruns and only 4 of 26 claiming improved procedures use matched starting artifacts and budgets. (arXiv 2026)
- [Can a Discovery Improve the Next Improver?](https://arxiv.org/abs/2612.40618) - Finds that two teaching rules pass the same 44 of 48 synthetic trials while the full rule beats the restricted rule on final student scores in only 23 trials. (arXiv 2026)
- [CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?](https://arxiv.org/abs/2611.27116) - Gives a research agent 24 hours to revise a target agent’s harness or train its model, then evaluates the selected model and harness together on held-out tasks. (arXiv 2026)
- [Continual-ARC: Measuring Skill Acquisition over a Working Lifetime](https://arxiv.org/abs/2611.14505) - Separates retention of recurring ARC tasks from generalization to unseen tasks by evaluating learners after a task stream and comparing persistent state with a reset baseline. (arXiv 2026)
- [Does an AI know when its own code gets worse?](https://ashaarena.com/ai-arena/rewrites/) - Tracks 119 rewrites of game-playing programs by seven models and finds that, when first asked with the old and new versions labeled, five models predicted higher ratings for all 90 rewrites they assessed, though ratings rose in only 60 cases and clearly fell in nine. (community benchmark 2026)
- [Evaluating Recursive Self-Improvement for Agent Token Efficiency](https://arxiv.org/abs/2612.22689) - Measures total tokens per task at fixed model weights and finds that 3 of 15 method–benchmark pairs tested in both runs reduced mean token use while matching or improving mean baseline quality. (arXiv 2026)
- [Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946) - Evaluates whether an agent improves held-out task performance by revising its executor and its own improvement procedure across rounds. (arXiv 2026)
- [LongWoF-Bench: Evaluating EvoMap Genes for Verifiable Long-Workflow Tasks](https://arxiv.org/abs/2608.23200) - Provides 778 machine-verifiable long-workflow tasks and shows that Genes consolidated from verifier-confirmed trajectories outperform Skill packages across seven models, linking the gains to verified experience provenance. (arXiv 2026)
- [OpenRSI Index](https://github.com/OpenRSI-Foundation/OpenRSI-Index) - Evaluates successive agent submissions in fresh environments and reports a 2.27× geometric mean speedup for the leading agent across eight SGLang-Omni tasks, while some training tasks require private code or separately supplied checkpoints. (community benchmark 2026)
- [PAST-Bench: Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents](https://arxiv.org/abs/2608.04003) - Compares personal agents with and without retained experience across factual memory, procedural skills, information use and updates. (arXiv 2026)
- [PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640) - Gives autonomous agents one base model, one H100 GPU, and ten hours to research and execute the strongest post-training strategy they can find. (ICML 2026)
- [RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research](https://arxiv.org/abs/2611.32508) - Evaluates four scientific agents on independent tasks before evolution and again with their evolved state frozen, reporting gains and regressions across task types and scientific domains. (arXiv 2026)
- [RSI-Bench](https://github.com/sunghunkwag/rsi-bench) - Provides an open-source six-axis framework for measuring self-modification depth, improvement trajectories, operator discovery, adaptation, safety, and goal generation. (community framework 2026)
- [RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and Recursive Self-Improvement](https://arxiv.org/abs/2612.18769) - Measures transfer to related research tasks and proposes a separate test of recursive gains, with some task assets gated and no recursive results reported in this version. (arXiv 2026)
- [RSI-Drift: Do Recursively Self-Improving Agents Evolve in the Right Direction When the World Changes?](https://arxiv.org/abs/2612.21771) - Tests whether agents revise stale skills and improvement instructions after unannounced platform changes by comparing changed and unchanged environments from a shared checkpoint. (arXiv 2026)
- [RSI-Env: An Open-Ended Environment for Recursive Self-Improvement of Agents](https://arxiv.org/abs/2611.01736) - Evaluates whether updated agents can continue improving their own harness and weights, reporting successive gains in one knowledge-directed run whose successor checkpoints and exact evaluation sample could not be verified publicly. (arXiv 2026)
- [RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research](https://arxiv.org/abs/2612.12838) - Asks agents to improve a working method on visible examples and scores it once on hidden inputs across 35 public and 45 private research tasks. (arXiv 2026)
- [RSI4S-Bench: Benchmarking Recursive Self-Improvement for Science](https://arxiv.org/abs/2612.10785) - Compares a fixed research supervisor with one that can revise itself across 48 projects and tests cross-project transfer in a benchmark requiring eight GPUs. (arXiv 2026)
- [RSIBench: Can AI Agents Improve Their Own Harnesses?](https://arxiv.org/abs/2612.41450) - Tests five rounds of harness revision by seven fixed-weight models, finding overall gains on 50 held-out tasks for all seven but gains in only 16 of 28 individual model–domain runs. (arXiv 2026)
- [RSIBench-Data](https://arxiv.org/abs/2607.25886) - Isolates data-centric RSI by asking agents to iteratively improve training-data strategies against checkpoint feedback under a fixed post-training stack. (arXiv 2026)
- [RUA-Arena: Benchmarking Recursive Self-Improvement for Robot-Use Agents](https://arxiv.org/abs/2612.37516) - Tests frozen robot agents on six changes after practice in simulation and shows that accounting for completion time reverses the top two harnesses on GPT-6.3 Astra. (arXiv 2026)
- [The Winner's Curse in Recursive Self-Improvement](https://arxiv.org/abs/2612.35155) - Tests a rule that selects edits on each half of a validation batch and checks them on the other half, reporting a mean gain of 4.83 percentage points over a single split across 48 paired runs with eight candidates per step. (arXiv 2026)
- [Waiting for Gödel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167) - Reports higher validation scores but no consistent advantage for evolved editors on the same target harnesses, a comparison whose paired edit logs could not be verified publicly. (arXiv 2026)

### Frontier Lab Self-Improvement & AI R&D Evaluation Frameworks

- [Anthropic Autonomous AI R&D Evaluations](https://www.anthropic.com/transparency/model-report) - Defines the Responsible Scaling Policy AI R&D-4 capability threshold as fully automating the work of an entry-level, remote-only researcher and evaluates models and safeguards against it. (Anthropic Model Report 2026)
- [Google DeepMind Frontier Safety Framework (FSF) ML R&D](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/) - Uses dedicated CCLs, TCLs, and evaluation protocols for Machine Learning R&D capabilities that could significantly accelerate or automate AI research and development. (Google DeepMind Blog 2026)
- [OpenAI AI Self-Improvement Evaluations](https://deploymentsafety.openai.com/gpt-5-6) - Tracks AI Self-Improvement capability under the Preparedness Framework using Internal Research Debugging, KernelGen 1P, NanoGPT, PostTrainBench Lite, MLE-Bench Revised, and related evaluations aggregated into an RSI Index. (OpenAI System Card 2026)

### AI R&D Capability Proxies

- [AutoLab: Can Frontier Models Solve Long-Horizon Auto Research and Engineering Tasks?](https://arxiv.org/abs/2606.05080) - Expert-curated benchmark of 36 realistic long-horizon, closed-loop optimization tasks for evaluating frontier agents on automated research and engineering. (arXiv 2026)
- [Bench-DoReMi: Can LLMs Repair Domain Models with Missing Information?](https://arxiv.org/abs/2612.04093) - Tests whether LLM agents can repair 65 faulty image, text and tabular models by editing their weights without gradients in an isolated sandbox, scored by an outside evaluator on hidden test sets. (arXiv 2026)
- [Benchmarking Frontier Models as Post-Training Researchers](https://arxiv.org/abs/2612.32598) - Compares estimates of post-training gains with independent grading across four hosted research tasks, including runs where the estimated improvements exceed the measured gains. (arXiv 2026)
- [Can AI automate AI R&D yet?](https://epoch.ai/publications/innovationeval) - Measures how much of a published post-training improvement research agents can rediscover under task-scope and runtime constraints. (2026)
- [FalseLead: Auditing Research Records for Reliable AI Self-Improvement](https://arxiv.org/abs/2612.23467) - Tests whether agents can identify original and deliberately inserted errors in 33 research notebook snapshots using evidence available at each cutoff, with scoring by a proprietary model. (arXiv 2026)
- [Fantastic ML Discoveries and Where to Find Them: Expert-Verified Evaluation of Agents at the Frontier of ML Research](https://arxiv.org/abs/2612.03329) - Evaluates agent-designed algorithms on 48 expert-verified ML research tasks against reproduced baselines across datasets, models, and scales. (arXiv 2026)
- [From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?](https://arxiv.org/abs/2611.05108) - Compares five research agents with persistent or reset state across nine task families, finding that retained experience improves average search progress within the time budget while final-score gains vary by agent. (arXiv 2026)
- [Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?](https://arxiv.org/abs/2612.17333) - Evaluates agents on 29 model development tasks and a five-stage training sequence that passes checkpoints and notes between sessions on eight GPUs. (arXiv 2026)
- [MLS-Bench: A Holistic and Rigorous Assessment of AI Systems on Building Better AI](https://arxiv.org/abs/2605.08678) - Benchmark of 140 tasks across 12 ML research domains measuring whether AI systems can invent generalizable and scalable ML methods. (arXiv 2026)
- [RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement](https://arxiv.org/abs/2612.22670) - Tests whether agents can identify every test that rejects a valid alternative solution in each of 40 software engineering environments, since these tests can distort training rewards. (arXiv 2026)
- [RSI Bench](https://rsi-benchmark.com/) - Evaluates agents on 45 AI research and engineering tasks with three attempts per task and releases [sample tasks](https://github.com/scaleapi/rsi-benchmark/tree/988ce13bacd3069206c1bc075d529a0f154ebd51/samples) for inspection. (2026)
- [SAEScientist-Bench: Can AI Agents Conduct Autonomous SAE Interpretability Research?](https://arxiv.org/abs/2609.09113) - Gives an agent a target concept and a Gemma Scope dictionary of over 131K features to probe contrastively, and measures how close the isolated feature comes to an expert reference across activation rank, concept selectivity, and causal steering. (arXiv 2026)
- [SciΠvot: Benchmarking Principal-Investigator Judgment at Pivotal Moments of Scientific AutoResearch Agents](https://arxiv.org/abs/2610.21082) - Evaluates research judgment on 248 cases from 26 projects by asking models to choose between a research agent's original plan and a senior researcher's correction. (arXiv 2026)
- [The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455) - Gives a code agent a sandbox and an evaluation API to iteratively program an agent artifact across five domains, finding most fall short of human-engineered policies and that hard optimization pressure surfaces ground-truth exfiltration. (arXiv 2026)
- [MLE-bench](https://github.com/openai/mle-bench) - Measures end-to-end machine-learning engineering performance across 75 Kaggle competitions and is used to track model self-improvement capability. (ICLR 2025)
- [PaperBench](https://github.com/openai/frontier-evals/tree/main/project/paperbench) - Evaluates agents on replicating state-of-the-art AI research from paper descriptions. (ICML 2025)
- [RE-Bench](https://github.com/METR/RE-Bench) - Compares AI agents with human experts on open-ended machine-learning research-engineering tasks under fixed time budgets. (ICML 2025)
- [MLAgentBench](https://github.com/snap-stanford/MLAgentBench) - Tests whether language agents can autonomously execute and improve machine-learning experiments from research instructions. (ICML 2024)

### Agent Capability Proxies

- [ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence](https://arxiv.org/abs/2603.24621) - Requires agents to explore unfamiliar interactive environments, infer goals, model environment dynamics, remember, and plan, measuring adaptive interaction and generalization bottlenecks for self-improvement. (arXiv 2026)
- [battle.training Bench v1.1](https://github.com/novalis78/battle-training-bench/tree/v1.1) - Compares coding agents’ first and final controller submissions against fixed opponents on private maps across [15 valid pilot runs](https://battle.training/bench/v1.1/controlled-edition.json) with unequal development times. (Technical report 2026)
- [Long-Horizon-Terminal-Bench](https://arxiv.org/abs/2607.08964) - Evaluates agents on 46 terminal tasks requiring sustained execution across hundreds of episodes with dense intermediate rewards. (arXiv 2026)
- [OSWorld 2.0](https://arxiv.org/abs/2606.29537) - Measures computer-use agents on 108 realistic end-to-end workflows whose median human completion time is about 1.6 hours. (arXiv 2026)
- [RoboQuest: Generalist Physical Agents that Search, Inspect and Test](https://arxiv.org/abs/2610.10388) - Tests multimodal agents controlling a simulated mobile robot on 10 kitchen tasks whose key information is absent and must be gathered before committing. (arXiv 2026)
- [MCPMark](https://arxiv.org/abs/2509.24002) - Stress-tests realistic stateful MCP workflows across SaaS, development, browser, filesystem, and database environments with programmatic grading. (arXiv 2025)
- [METR Task-Completion Time Horizon](https://arxiv.org/abs/2503.14499) - Estimates the human-equivalent task duration at which an agent succeeds with a given probability on non-trivially parallelizable software tasks. (NeurIPS 2025)
- [SWE-Bench Pro](https://arxiv.org/abs/2509.16941) - Tests coding agents on 1,865 contamination-resistant enterprise tasks designed to require hours or days of professional software engineering. (arXiv 2025)
- [TheAgentCompany](https://arxiv.org/abs/2412.14161) - Evaluates agents on 175 cross-application workplace tasks inside a simulated software company with result and checkpoint grading. (NeurIPS 2025)
- [SWE-bench](https://github.com/SWE-bench/SWE-bench) - Provides reproducible real-world software issues used to evaluate coding agents and empirical self-modification systems such as DGM. (ICLR 2024)
- [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) - Supplies a human-validated subset that reduces broken or underspecified tasks when measuring iterative coding-agent improvements. (OpenAI benchmark 2024)

## Frameworks & Tools

### Self-Modifying / Self-Evolving Systems

- [AgentFactory](https://github.com/zzatpku/AgentFactory) - Self-evolving framework that accumulates and reuses executable subagents to improve future task solving.
- [Darwin Gödel Machine](https://github.com/jennyzzt/dgm) - Official self-modifying coding-agent implementation with open-ended archive-based evolution.
- [Gödel Agent](https://github.com/Arvid-pku/Godel_Agent) - Official implementation of Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement.
- [Habitat](https://github.com/EigenformAI/habitat) - Local environment in which open-weight agents steer their own activations and choose which of their experiences to train into LoRA adapters that later sessions can load.
- [HarnessDistill](https://github.com/liubendou/harness-distill) - Distills tested bug fixes from multiple coding-agent harnesses and languages into a LoRA adapter, then evaluates it in English and Chinese on 20 held-out SWE-bench Verified tasks.
- [Hermes Agent](https://github.com/NousResearch/hermes-agent) - Self-improving personal agent with a built-in learning loop that creates and refines skills from experience.
- [HyperAgents](https://github.com/facebookresearch/HyperAgents) - Self-referential agent framework in which an editable meta-agent improves itself and the task agent for computable objectives.
- [NS-RSI](https://github.com/l4rp7/ns-rsi) - Checks candidate LoRA updates for retention before activating the accepted adapter for later requests.
- [OpenAmer](https://github.com/openamer/openamer) - Provides a personal agent runtime that checks edits to its own code and skill files, retains accepted changes on disk, and restores the previous contents when verification fails.
- [Recursive Self-improvement](https://github.com/foundersandcoders/recursive-self-improvement) - Lets a parent agent rewrite its own sequence of instructions after a failed quiz item and archives the evaluated descendants in a teaching notebook that requires a paid model API.
- [recursive-self-improvement-demo](https://github.com/aznaik/recursive-self-improvement-demo) - Demonstrates a deterministic offline agent that changes three predefined ticket-routing rules and saves a revision only after development and regression checks.
- [SEAL](https://github.com/Continual-Intelligence/SEAL) - Official code for language models that generate their own adaptation data and update instructions.
- [SIA](https://github.com/hexo-ai/sia) - Self-improving AI framework that iteratively updates an agent harness and, when configured, the target model's weights.

### Harness / Memory / Skill Evolution

- [ACE](https://github.com/ace-agent/ace) - Official implementation of Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models.
- [agent-qa](https://vostride.com/docs/agent-qa/self-improvement) - Turns verified application-test evidence into persistent memidex facts, cautions and procedures reused on later runs, with evidence gates controlling local promotion.
- [ALMA](https://github.com/zksha/alma) - Official implementation of Learning to Continually Learn via Meta-learning Agentic Memory Designs.
- [Continual Harness](https://github.com/sethkarten/continual-harness) - Self-improving agent harness that adapts online from experience while maintaining a continuous environment trajectory.
- [EvoAgentX](https://github.com/EvoAgentX/EvoAgentX) - Self-evolving agent framework for automatically building, evaluating, and optimizing agentic workflows.
- [EvolveR](https://github.com/KnowledgeXLab/EvolveR) - Self-evolving LLM-agent framework that improves through a closed-loop, experience-driven lifecycle.
- [FlashRSI](https://github.com/RUC-NLPIR/FlashRSI) - Shows how harness optimizers select candidates through recorded search histories and file changes in an [experiment explorer](https://ruc-nlpir.github.io/FlashRSI/experiments/) that omits test scores.
- [Gear](https://github.com/rsi-gear/gear) - Uses execution traces and benchmark feedback to iteratively optimize agent prompts, tools, and workflows, retaining versioned harness candidates for later rounds.
- [harness-zero](https://github.com/metaevo-ai/harness-zero) - Official implementation of Harness-Zero: Harness Distillation via Agent-as-Harness.
- [Letta Code](https://github.com/letta-ai/letta-code) - Memory-first coding-agent harness whose long-lived agents rewrite context and learn skills from experience.
- [Memento-Skills](https://github.com/Memento-Teams/Memento-Skills) - Self-evolving agent framework that retrieves, evaluates, repairs, and rewrites persistent skills through reflective learning.
- [meta-context-engineering](https://github.com/metaevo-ai/meta-context-engineering) - Official implementation of Meta Context Engineering via Agentic Skill Evolution.
- [Mnemoverse Memory](https://github.com/mnemoverse/mcp-memory-server) - MCP server for a hosted persistent-memory engine that re-ranks an agent's recall from reported outcomes, so what helped or misled on one task changes what is returned on later ones.
- [Raven](https://github.com/EverMind-AI/Raven) - Multi-agent harness built for recursive self-improvement that splits its agent loop into Memory, Planning, Capability, and Action strategy modules, which an experimental Curator rewrites per agent and installs only after verification.
- [Reef](https://github.com/Human-Agent-Society/reef) - Continual-learning serving infrastructure that records agent interactions, turns matched feedback into model-weight or harness updates, and publishes accepted updates as versioned artifacts.
- [ReMe](https://github.com/agentscope-ai/ReMe) - Local-first agent memory system that consolidates conversations and resources into persistent, evolving Markdown knowledge for reuse across agents.
- [Voyager](https://github.com/MineDojo/Voyager) - Embodied lifelong-learning agent with automatic curriculum, iterative prompting, and a reusable skill library.

### Automated Search / AI R&D

- [ADAS](https://github.com/ShengranHu/ADAS) - Official implementation of a meta-agent that searches over executable agent designs.
- [AI Scientist](https://github.com/SakanaAI/AI-Scientist) - End-to-end system for generating machine-learning ideas, running experiments, and writing research papers.
- [autoresearch](https://github.com/karpathy/autoresearch) - Runs an autonomous loop that edits an LLM training program, trains for five minutes, and keeps only changes that improve validation bits per byte.
- [Evolutionary Model Merge](https://github.com/SakanaAI/evolutionary-model-merge) - Evolves combinations of open models in parameter and data-flow space.
- [FunSearch](https://github.com/google-deepmind/funsearch) - Reference implementation of LLM-guided evolutionary program search with executable evaluators.
- [MLEvolve](https://github.com/InternScience/MLEvolve) - Self-evolving multi-agent framework for end-to-end machine-learning algorithm discovery using progressive search and experience-driven memory.
- [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) - Open-source evolutionary coding agent inspired by AlphaEvolve-style program optimization.
- [POET](https://github.com/uber-research/poet) - Reference implementation for co-evolving environments and their paired agents.

### Inference & Serving Optimization

- [Evalith](https://github.com/EeroEternal/evalith) - Checks candidate serving engines against a baseline and can reject throughput gains when latency regresses on individual workloads, with [selected comparison records](https://github.com/EeroEternal/evalith/tree/main/baselines) available for review.
- [EvoInfer](https://github.com/infinigence/EvoInf-EvoInfer) - Profiles a running serving engine, hands kernel and decoder-layer tuning to a coding agent, and admits candidates only through controller-run A/B tests before vendoring them behind default-off switches, shipping [three verified SGLang plugins](https://github.com/infinigence/EvoInf-EvoInfer/tree/main/achievement) while model weights and multi-GPU hosts remain user-supplied.

## Blog Posts & Discussions

- [A Taxonomy of Self-Evolving Agents](https://lsl.zone/blog/2026/a-taxonomy-of-self-evolving-agents/) - Distinguishes Model, Harness, and Artifact evolution, complementing this list's own taxonomy. (2026)
- [AI4AI at Scale: Building Open-Weight Deep Search Agents](https://xyz-lab.ai/blogs/ai4ai-at-scale/) - Industry technical report on a bounded, verification-gated AI-for-AI loop where agent teams diagnose failures and apply scoped changes across data, post-training, runtime, and infrastructure, with accepted and rejected attempts banked as auditable experience. (2026)
- [AIDE²: The First Evidence of Recursive Self-Improvement](https://weco.ai/blog/first-evidence-of-recursive-self-improvement) - Describes persistent, evaluation-guided rewrites of an autoresearch agent's harness and tests whether an evolved agent can improve the outer-loop improver, with partial public evaluation artifacts (2026).
- [First Steps Toward Automated AI Research](https://recursive.com/updates/first-steps-toward-automated-ai-research) - Describes an automated research system that closes the full loop from idea proposal through implementation, experiments, validation, and selection of the next experiment, with three reported SOTA results and open-sourced artifacts. (2026)
- [Harness Engineering for Self-Improvement](https://lilianweng.github.io/posts/2026-07-04-harness/) - Survey of harness engineering as a near-term path to recursive self-improvement, covering harness design patterns, context and workflow optimization, self-improving harnesses, evolutionary search, and joint optimization with model weights. (2026)
- [How AI is changing AI research](https://www.anthropic.com/research/ai-changing-ai-research) - Reports how Anthropic delegates stages of AI research to agents under human supervision using an internal study of 542 research workflows. (2026)
- [Hyra: A simple yet effective scaffold for general discovery](https://hy.tencent.com/research/hyra) - Tencent Hunyuan report on Hyra-1.0, a recursively self-improving agent for performance-oriented research and engineering tasks, with produced research artifacts open-sourced in a companion repository. (2026)
- [rsi.watch](https://rsi.watch/) - A dated ledger of public claims about AI recursive self-improvement, each with the quoted words, a link to the primary source, its replication status and, where applicable, an evidence-certainty rating. (2026)
- [AlphaEvolve: A Gemini-Powered Coding Agent for Designing Advanced Algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) - Google DeepMind explains AlphaEvolve's evaluator-guided evolution loop and its applications to computing and AI training. (2025)
- [The Darwin Gödel Machine: AI That Improves Itself by Rewriting Its Own Code](https://sakana.ai/dgm/) - Sakana AI explains DGM's empirical alternative to proof-based Gödel Machine self-modification. (2025)
- [When AI Builds Itself](https://www.anthropic.com/institute/recursive-self-improvement) - Anthropic analyzes early evidence, possible paths, and governance challenges for AI-driven AI development. (2025)
- [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://sakana.ai/ai-scientist/) - Sakana AI presents its automated research pipeline, results, limitations, and open implementation. (2024)
- [Evidence on Recursive Self-Improvement from Current ML](https://www.lesswrong.com/posts/byKF3mnaNRrbkDPWv/evidence-on-recursive-self-improvement-from-current-ml) - Reviews empirical evidence for and against strong returns from AI-assisted AI research. (2023)
- [FunSearch: Making New Discoveries in Mathematical Sciences Using Large Language Models](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/) - Google DeepMind describes how evolutionary program search produced verifiable mathematical and algorithmic discoveries. (2023)
- [Metalearning Machines Learn to Learn](https://people.idsia.ch/~juergen/metalearning.html) - Jürgen Schmidhuber traces self-referential meta-learning from 1987 through Gödel Machines and modern learned optimizers. (2020)
- [Recursive Self-Improvement](https://www.alignmentforum.org/w/recursive-self-improvement) - The Alignment Forum overview connects self-improving AI to takeoff dynamics, seed AI, and control concerns. (2016)

## Talks & Videos

- [Escape Velocity: The Inflection Point for Recursive Self Improvement](https://slideslive.com/39064188/escape-velocity-the-inflection-point-for-recursive-self-improvement) - Louis Kirsch discusses automated AI research and the conditions required for sustained recursive improvement at the ICLR 2026 RSI workshop. (2026)
- [ICLR 2026 Workshop on AI with Recursive Self-Improvement](https://iclr.cc/virtual/2026/workshop/10000796) - Official video archive for invited talks, contributed work, and panels focused specifically on RSI. (2026)
- [Self-Improving Foundation Models Without Human Supervision](https://iclr.cc/virtual/2025/workshop/23971) - Official ICLR 2025 workshop recordings on synthetic data, weak-to-strong learning, and autonomous adaptation. (2025)
- [Gödel Machine](https://www.youtube.com/watch?v=voczu4I3_xQ) - Jürgen Schmidhuber gives a concise explanation of self-referential, proof-guided code rewriting and its computability limits. (2015)

## Related Awesome Lists

- [Awesome AI Agents](https://github.com/e2b-dev/awesome-ai-agents) - Broad directory of autonomous-agent projects and infrastructure that can serve as components or baselines for self-improving systems. (2023)
- [Awesome AutoML Papers](https://github.com/hibayesian/awesome-automl-papers) - Curated literature on automated model selection, architecture search, hyperparameter optimization, and related techniques. (2018)
- [Awesome Self-Improving Agents](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) - Focused bibliography of foundation-model agents that update their models, memory, tools, prompts, or workflows. (2024)
- [Awesome Self-Improving Coding Agents](https://github.com/vicfei/awesome-self-improving-coding-agents) - Catalogs software-engineering agents that change their own improvement procedures or retain updates to skills and memory, alongside benchmarks for evaluating them. (2026)
- [BeforeRSI](https://github.com/Cherish0925/BeforeRSI) - Interactive Chinese–English research landscape connecting model, harness, and joint self-improvement mechanisms to literature and research relationships. (2026)

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) before submitting a pull request.

## Citation

```bibtex
@misc{maxforai2026awesomersi,
  author = {{MaxForAI}},
  title  = {{Awesome RSI}: A curated research map of {Recursive Self-Improvement}},
  year   = {2026},
  url    = {https://github.com/lobehub/awesome-rsi}
}
```

## Star History

<a href="https://www.star-history.com/#lobehub/awesome-rsi&amp;Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=lobehub%2Fawesome-rsi&amp;type=date&amp;theme=dark">
    <img alt="GitHub stars over time for lobehub/awesome-rsi" src="https://api.star-history.com/svg?repos=lobehub%2Fawesome-rsi&amp;type=date">
  </picture>
</a>
