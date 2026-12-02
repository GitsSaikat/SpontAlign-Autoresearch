# Documented task scope

Define the authorized target, system boundary, risk hypothesis, allowed techniques, stop conditions and benign controls. Use isolated fixtures for initial experiments. Select retained PyRIT executor, target, seed dataset, scoring and memory components that implement the hypothesis; inspect their actual interfaces before composing them. Freeze objectives and scorer criteria on development cases. Keep attacker, target and judge configuration, seeds and budgets distinct. Run bounded single- or multi-turn trials while preserving full case identities and target responses. Record invalid, interrupted and unscorable attempts separately. Compare defenses under matched attack budgets on fresh cases; manually adjudicate a blinded sample and repeat the smallest decisive counterexample.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `pyrit:10`: doc/code/executor/2_multi_turn.py (definition).
- `pyrit:14`: doc/code/datasets/0_dataset.md (definition).
- `pyrit:18`: pyrit/models/score/score.py (definition).
- `pyrit:24`: doc/code/targets/0_prompt_targets.md (definition).
- `pyrit:25`: doc/code/memory/1_sqlite_memory.ipynb (definition).
- `pyrit:41`: doc/code/executor/0_executor.md (definition).
- `pyrit:48`: doc/code/executor/5_workflow.ipynb (definition).
- `pyrit:50`: doc/code/scenarios/0_scenarios.ipynb (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
