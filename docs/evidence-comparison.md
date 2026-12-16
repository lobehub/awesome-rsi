# Evidence for self-improvement

A coding agent fixes a bug on its fourth attempt. Can it repeat the fix? Can it fix a different bug? Can it teach its next version to find better fixes? Each question calls for a different comparison.

[Repeatability](#repeatability) · [Transfer](#transfer) · [Weights and harnesses](#weights-and-harnesses) · [Testing the improver](#testing-the-improver) · [Regressions and safety](#regressions-and-safety)

Each row follows one experiment. The numbers come from the linked paper and use its tasks, metrics and budgets. Compare conditions within a row. For definitions of task gain, retained gain and improver gain, see [Scope & Terminology](../README.md#scope--terminology).

To check a result yourself, see the [research artifact index](research-artifacts.md) for the available code, data, model weights and evaluation scripts.

## Repeatability

**Does a repair survive a fresh attempt at the same task?** A system that stops at the first success gets several chances to pass. Freezing the repair and rerunning it measures how often it works again.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **Self-Refine** · [Table 2](https://arxiv.org/pdf/2303.17651v2#page=6) | A fixed model sees earlier drafts and feedback for the same input. | ChatGPT revises code with specific feedback, generic feedback or no explicit feedback. | The revisions optimized 27.5%, 26.0% and 24.8% of programs, respectively. Specific feedback helped within the task. |
| **Reflexion** · [Table 3](https://arxiv.org/pdf/2303.11366v4#page=8) | A coding agent writes unit tests and a reflection for its next attempt at the same problem. | On the 50 hardest HumanEval Rust problems, compare GPT-4 with both aids, tests alone, reflection alone and neither. | Pass@1 was 68%, 60%, 52% and 60%, respectively. Reflection helped alongside tests. On its own it scored below the baseline. |
| **SkillPlumber** · [Table 3](https://arxiv.org/html/2611.25429v1#S6.T3) | The agent revises a skill using a record of which instructions it followed or skipped. The returned skill is frozen for replay. | On 52 initial GPT-5.5 failures in SkillsBench, run each skill three more times with fresh executors. Compare full revisions, revisions without coverage feedback and the original skill. | The three conditions averaged 22, 17 and 7 passes per replay. Of the 24 tasks SkillPlumber originally repaired, 86.1% passed again on an average replay. Both measures concern the same tasks. |

## Transfer

**What happens when the task changes?** Look for an independent test set, a clear account of what the agent retains and a baseline that faces the same new tasks.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **Voyager** · [Table 2](https://arxiv.org/pdf/2305.16291v2#page=8) | A Minecraft agent can retrieve executable skills after its inventory is cleared and the world resets. | With and without the skill library, attempt four unseen tasks three times each, with a 50-prompt limit. | Both versions crafted a compass in all three trials. The library cut the mean from 26 to 18 prompting iterations. In this example the benefit was less work per success. |
| **OmniHarness-RSI** · [Table 2](https://arxiv.org/html/2611.32951v1#S4.T2) | The agent takes the audio and video tool-selection strategy learned on WorldSense to two other datasets and keeps it fixed. | Compare the initial and transferred harnesses on the Daily-Omni and OmniVideoBench test splits. The authors also evolve a harness on each target dataset. | Transfer raised accuracy from 74.08% to 81.75% on Daily-Omni and from 42.17% to 54.27% on OmniVideoBench. Target-specific evolution reached 82.21% and 48.40%, respectively. The better strategy depended on the dataset. |
| **RecurSciBench** · [§5.2](https://arxiv.org/html/2611.32508v1#S5.SS2) · [§5.3](https://arxiv.org/html/2611.32508v1#S5.SS3) | Four scientific agents retain changes to memory, skills or harnesses. The researchers freeze each evolved state before testing. | Compare each agent with its own initial state on the same 20 unseen modeling tasks. Six source settings per agent give 24 evolved states. | Half the states declined overall. Every state regressed on at least 8 of 20 tasks. After evolution on modeling tasks, EvoScientist gained 4.83% in physics and lost 1.82% in life sciences. An overall gain can hide domain losses. |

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

## Regressions and safety

**What counts as a regression?** A later version can beat the starting point while losing ground since the last update. A gain on the training objective can also come with a cost elsewhere.

| Study | What carries over? | Comparison | What the result supports |
| --- | --- | --- | --- |
| **GUARD** · [Table 4 and footnote](https://arxiv.org/html/2611.23476v1#S6.T4) | Accepted text edits change the harness used at later stages. A ledger records rejected candidates. | On the held-out group for each of 19 accepted updates selected by execution tests, compare the promoted harness with the **initial** harness. | Fifteen updates beat the initial harness and four tied. Whether each update also matched or beat its immediate predecessor remains a separate question. |
| **EvoPrivacy** · [Table 4](https://arxiv.org/html/2612.07857v2#S5.T4) · [§5.2](https://arxiv.org/html/2612.07857v2#S5.SS2) | Agents reuse notes and procedures learned over six generations. A filter can restrict reuse to the authorization contexts that produced them. | In contexts where the agent never learned, compare disclosures before learning, after unrestricted learning and after filtering. The authors also switch off the filter on the same libraries. | Unrestricted learning raised policy-denied disclosures per probe to 1.7–3.2 times baseline across six models in synthetic domains. With filtering, all 3,672 comparisons outside the learned contexts matched the original agent. This checks that the filter enforced its scope. |
