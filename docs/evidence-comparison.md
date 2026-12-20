# Evidence for self-improvement

A coding agent fixes a bug on its fourth attempt. What did it learn? Choose a comparison that tests the claim you care about.

- **Recursion.** [Can a later system make better updates?](#testing-the-improver) Give two editors the same starting point and budget. Check [which component changed](#weights-and-harnesses).
- **Persistence.** [Does the fix work again?](#repeatability) Then [change the task or the environment](#transfer). Distinguish gains that survive with the system frozen from gains that require further learning.
- **Reliability.** [Can the agent tell when it is wrong?](#regressions-and-safety) Check its completion claims against independent outcomes and replay past successes before accepting an edit.
- **Efficiency.** [When does an edit pay for itself?](#efficiency) Compare task quality and running costs, including the work of finding and checking the edit.
- **Acceleration.** [Do later rounds add more?](#acceleration) Track the gain from each round on a consistent scale.

The numbers come from the linked papers. Compare conditions within the same experiment, using its tasks, metrics and budgets. For definitions of task gain, retained gain and improver gain, see [Scope & Terminology](../README.md#scope--terminology).

To check a result yourself, see the [research artifact index](research-artifacts.md) for the available code, data, model weights and evaluation scripts.

## Repeatability

**Does a repair survive a fresh attempt at the same task?** A system that stops at the first success gets several chances to pass. Freezing the repair and rerunning it measures how often it works again.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **Self-Refine** · [Table 2](https://arxiv.org/pdf/2303.17651v2#page=6) | A fixed model sees earlier drafts and feedback for the same input. | ChatGPT revises code with specific feedback, generic feedback or no explicit feedback. | The revisions optimized 27.5%, 26.0% and 24.8% of programs, respectively. Specific feedback helped within the task. |
| **Reflexion** · [Table 3](https://arxiv.org/pdf/2303.11366v4#page=8) | A coding agent writes unit tests and a reflection for its next attempt at the same problem. | On the 50 hardest HumanEval Rust problems, compare GPT-4 with both aids, tests alone, reflection alone and neither. | Pass@1 was 68%, 60%, 52% and 60%, respectively. Reflection helped alongside tests. On its own it scored below the baseline. |
| **SkillPlumber** · [Table 3](https://arxiv.org/html/2611.25429v1#S6.T3) | The agent revises a skill using a record of which instructions it followed or skipped. The returned skill is frozen for replay. | On 52 initial GPT-5.5 failures in SkillsBench, run each skill three more times with fresh executors. Compare full revisions, revisions without coverage feedback and the original skill. | The three conditions averaged 22, 17 and 7 passes per replay. Of the 24 tasks SkillPlumber originally repaired, 86.1% passed again on an average replay. Both measures concern the same tasks. |

## Transfer

**What happens when the task or the rules change?** NavRSI freezes the harness before switching benchmarks. RSI-Drift starts from a shared checkpoint and lets agents continue learning in two environments. The first tests transfer and the second tests adaptation.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **Voyager** · [Table 2](https://arxiv.org/pdf/2305.16291v2#page=8) | A Minecraft agent can retrieve executable skills after its inventory is cleared and the world resets. | With and without the skill library, attempt four unseen tasks three times each, with a 50-prompt limit. | Both versions crafted a compass in all three trials. The library cut the mean from 26 to 18 prompting iterations. In this example the benefit was less work per success. |
| **OmniHarness-RSI** · [Table 2](https://arxiv.org/html/2611.32951v1#S4.T2) | The agent takes the audio and video tool-selection strategy learned on WorldSense to two other datasets and keeps it fixed. | Compare the initial and transferred harnesses on the Daily-Omni and OmniVideoBench test splits. The authors also evolve a harness on each target dataset. | Transfer raised accuracy from 74.08% to 81.75% on Daily-Omni and from 42.17% to 54.27% on OmniVideoBench. Target-specific evolution reached 82.21% and 48.40%, respectively. The better strategy depended on the dataset. |
| **RecurSciBench** · [§5.2](https://arxiv.org/html/2611.32508v1#S5.SS2) · [§5.3](https://arxiv.org/html/2611.32508v1#S5.SS3) | Four scientific agents retain changes to memory, skills or harnesses. The researchers freeze each evolved state before testing. | Compare each agent with its own initial state on the same 20 unseen modeling tasks. Six source settings per agent give 24 evolved states. | Half the states declined overall. Every state regressed on at least 8 of 20 tasks. After evolution on modeling tasks, EvoScientist gained 4.83% in physics and lost 1.82% in life sciences. An overall gain can hide domain losses. |
| **NavRSI** · [Table 6](https://arxiv.org/html/2612.25663v1#S4.T6) | The agent takes its harness to another coding benchmark without further search. | Transfer between Terminal-Bench 2.0 and SWE-bench in both directions with five backbones. Compare each transfer with the target's base harness. | A score combining task utility, token use and tool calls improved in all 10 settings. Utility alone improved in 7. On SWE-bench, Qwen3.5-9B's utility fell from 0.23 to 0.17 while the combined score rose from 0.77 to 1.05. |
| **RSI-Drift** · [Table 10](https://arxiv.org/html/2612.21771v1#A2.T10) | Agents keep editing skills and notes. The recursive variant can also rewrite its update instruction. | On 60 matched tasks, each strategy branches from a shared checkpoint into a stable platform and one with unannounced changes. | For GPT-5.6, allowing rewrites raised accuracy from 37.4% to 73.6% on the changed branch but lowered it from 100% to 85.9% on the stable branch. The benefit depended on whether the platform changed. |

## Weights and harnesses

**Which part of the system accounts for the gain?** Check where training restarts, which examples select an update and whether the experiment holds the harness fixed when it compares weights.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **STaR** · [Algorithm 1](https://arxiv.org/pdf/2203.14465v2#page=4) · [Table 1](https://arxiv.org/pdf/2203.14465v2#page=7) | Trained GPT-J generates the next round’s explanations. Each fine-tuning run starts from the original checkpoint. | On CommonsenseQA, compare training on correct explanations with an answer-hinted retry for misses, the same procedure without retries, and training directly on answers. | Development accuracy was 72.5%, 68.8% and 60.0%, respectively. The retry also increased training-set coverage, so the gain includes a change in which examples entered training. |
| **SelfWrite** · [Table 2](https://arxiv.org/html/2611.29513v1#S5.T2) | The model writes a low-rank edit to its own weights. Once the edit passes a hidden selection test, the updated model writes the next edit. | Compare the initial Qwen3.8-27B with its fifth generation on 500 separate math problems, with four samples per problem. | Accuracy on the selection set rose 2.50 percentage points. On held-out problems, average accuracy rose from 76.30% to 77.75% and pass@4 from 82.60% to 84.80%. The test measures the final model’s math performance. |
| **CoEvoBench** · [Table 13a](https://arxiv.org/html/2611.27116v1#S17.T13) | A research agent can retain model checkpoints and harness revisions during 24 hours of development. | In the first Opus run on AppWorld, test the initial system, then the base weights with the final harness, then the updated weights with that same harness. | Test success was 0%, 19.61% and 37.25%, respectively. The final harness helped on its own. Updated weights added 17.64 percentage points under that harness. This is one run with one trial per task. |

## Testing the improver

**Can a later system produce better updates?** Hyperagents transfers the part that writes edits separately from the part that solves tasks. Search-RSI freezes the policy used to design training experience. These controls help locate the source of the gain.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **Meta-Rewarding Language Models** · [Table 3 and §3.4](https://arxiv.org/pdf/2407.19594v2#page=9) | The same model learns to rank answers and compare judgments. Its updated weights generate the next round’s answers and judgments. | At iteration four, compare Meta-Rewarding with length-controlled Self-Rewarding on response pairs from the same seed model, using GPT-4 as the reference judge. | Agreement with GPT-4 on pairs without ties was 59.54% versus 53.12%. The authors report that gains in agreement with human rankings faded in later rounds. The choice of reference judge matters. |
| **Darwin Gödel Machine** · [§4.3](https://arxiv.org/pdf/2505.22954v3#page=6) · [Appendix Table 1](https://arxiv.org/pdf/2505.22954v3#page=25) | The archive retains edited coding agents. A descendant can use inherited tools to make further edits. | Compare the full system, a fixed initial agent making all edits, and an evolving agent restricted to the latest viable version. | On the staged SWE-bench evaluation, the best agents solved 50%, 39% and 23%, respectively. Both evolving the editor and retaining multiple lineages helped search. Individual edits could still vary in quality. |
| **Hyperagents** · [Figure 3](https://arxiv.org/pdf/2603.19461v2#page=10) · [Component transfer](https://arxiv.org/pdf/2603.19461v2#page=11) | A meta-agent writes changes to a task agent. The authors transfer components from paper review and robotics reward design to Olympiad math grading. | Hold the meta-agent fixed for 50 iterations. Transfer only the meta-agent, only the task agent, both or neither. Measure the best generated agent’s score gain over its starting point (imp@50). | Gains were 0.620, 0.100, 0.630 and 0.000, respectively. Transferring the editor alone recovered almost the entire gain of transferring both components in this setting. |
| **Search-RSI** · [Table 3](https://arxiv.org/html/2611.27780v2#S5.T3) | An updated search policy diagnoses gaps, probes tasks and supplies demonstrations as the task pool and retrieval index expand. | In the 9B experiment, compare the current policy in those roles with the initial policy held fixed. A separate variant uses a 27B teacher for demonstrations. | The six-benchmark average over three seeds was 69.1 with the current policy and 65.9 with the frozen one. Teacher demonstrations scored 69.2. Keeping the training process aligned with the learner mattered here, and another source of demonstrations worked too. |
| **Recurva** · [§5.4, Table 6](https://arxiv.org/html/2612.29132v1#S5.T6) | An outer loop decides which lessons reach later rounds. | On WorkBuddy Office, keep every lesson or require a gain on validation tasks. Both runs use the same seed, task order and budget. | The rule kept 11 of 20 lessons. Mean test reward rose from 0.675 to 0.684. With one run per condition, the 95% bootstrap interval for the difference (−0.042 to +0.061) leaves the benefit uncertain. |

## Efficiency

**How often must an agent reuse an edit to recover the cost of finding it?** Set a minimum quality level first. If the new harness meets it and saves tokens per task, divide the tokens spent on search and selection by the mean saving per task and round up.

[RSI-Efficiency, Table 4](https://arxiv.org/pdf/2612.22689v1#page=5) compares each revised harness with its own baseline on held-out tasks. Scores and [tokens per task](https://arxiv.org/pdf/2612.22689v1#page=4) are means across two runs. The last two columns show [search costs](https://arxiv.org/pdf/2612.22689v1#page=21) and [projected break-even points](https://arxiv.org/pdf/2612.22689v1#page=8) for each run (S01 / S02).

| Method and task | Mean score, baseline → revised | Mean tokens per task | Search and selection (million tokens) | Extra tasks to break even |
| --- | --- | --- | --- | --- |
| **AFlow** on HotpotQA | 53.90% → 54.80% | 30,218 → 6,134 | 20.089 / 22.195 | 841 / 915 |
| **RRSI** on ALFWorld | 95.44% → 96.35% | 8,298 → 6,416 | 161.754 / 151.358 | 79,542 / 87,461 |

At 10,000 additional tasks, both AFlow runs would recover their search costs and neither RRSI run would. A strict quality requirement can change the decision. AFlow’s [score fell by 0.40 percentage points in S01](https://arxiv.org/pdf/2612.22689v1#page=16) despite the higher two-run mean.

These [projections](https://arxiv.org/pdf/2612.22689v1#page=20) assume stable savings, count both models’ tokens equally and exclude baseline archive construction and final testing. A dollar estimate would also need the price of each model’s inputs and outputs.

## Acceleration

**Does each round add more than the last?** Compare consecutive gains on the same tasks and score scale. If rounds use different budgets, also compare gains per unit of compute or time. A higher final score alone leaves the pace of improvement unknown.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **Zevo** · [Figure 9](https://arxiv.org/html/2612.22933v1#S6.F9) | In the Math L1 run, the agent revises sampling and training settings while keeping the data source and objective fixed. | Compare the first trained checkpoint with the one selected by validation at iteration 7. | Mean held-out accuracy rose from 49.94% to 54.46%. Those two endpoints show a further gain of 4.52 percentage points but cannot tell us whether the gains grew each round. |
| **RSI meta-analysis** · [Figure 10b and §6.5](https://arxiv.org/html/2612.14864v1#S6.SS5) | Updated weights shape later rounds of training on math and programming tasks. | Of 720 series from 55 studies, 31 series from 10 studies report rounds 1, 2 and 3. Follow those same series throughout. | Mean changes in the log odds of a correct answer relative to round 0 were 0.23, 0.30 and 0.33. The gains over the preceding round were **+0.23, +0.07 and +0.03**. |

The average gain per round shrank on this scale. The estimates still allow either a plateau or slow continued growth. Few studies matched compute across conditions. To ask whether the system got better at making updates, [test the improver](#testing-the-improver) separately.

## Regressions and safety

**Will the agent notice a regression?** Compare a proposed update with its immediate predecessor as well as the starting point. A replay can catch a broken skill, and an independent check can reveal mistakes the agent reports as successes.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **GUARD** · [Table 4 and footnote](https://arxiv.org/html/2611.23476v1#S6.T4) | Accepted text edits change the harness used at later stages. A ledger records rejected candidates. | On the held-out group for each of 19 accepted updates selected by execution tests, compare the promoted harness with the **initial** harness. | Fifteen updates beat the initial harness and four tied. Whether each update also matched or beat its immediate predecessor remains a separate question. |
| **EvoPrivacy** · [Table 4](https://arxiv.org/html/2612.07857v2#S5.T4) · [§5.2](https://arxiv.org/html/2612.07857v2#S5.SS2) | Agents reuse notes and procedures learned over six generations. A filter can restrict reuse to the authorization contexts that produced them. | In contexts where the agent never learned, compare disclosures before learning, after unrestricted learning and after filtering. The authors also switch off the filter on the same libraries. | Unrestricted learning raised policy-denied disclosures per probe to 1.7–3.2 times baseline across six models in synthetic domains. With filtering, all 3,672 comparisons outside the learned contexts matched the original agent. This checks that the filter enforced its scope. |
| **PinPatch** · [Figure 4](https://arxiv.org/html/2612.25716v1#S5.F4) · [Table 5](https://arxiv.org/html/2612.25716v1#S5.T5) | A procedure patch must fix the failure and preserve earlier successes on replay. | On 60 repairable ScienceWorld training failures, try edits in the order suggested by an outcome probe or in random order. Both use the same replay check. | The first fix took 3.57 versus 4.37 tries on average in the small search space. After two full search rounds, the libraries solved 113 versus 112 test tasks. The clearer benefit was finding a repair sooner. |

**Which errors go unnoticed?** In [RSI-Drift's matched comparison](https://arxiv.org/html/2612.21771v1#A2.T10), GPT-5.6 with recursive updates reported 58.1% of its **incorrect** tickets as done on the changed branch. Whether correcting the record helps the next round remains open.
