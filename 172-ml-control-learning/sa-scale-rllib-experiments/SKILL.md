---
name: sa-scale-rllib-experiments
description: "Use when you need to test RLlib scaling without changing the learning experiment."
---

# Scale RLlib experiments

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the algorithm, environment, independent runs, sample budget and the scaling question.
2. Resolve the retained AlgorithmConfig, Learner, connector and environment definitions for a tiny local reference.
3. Check policy/module identity, preprocessing, termination semantics and sample counts before increasing workers or learners.
4. Change one resource/concurrency dimension at a time; record throughput, policy lag, batch composition, training costs and learning outcomes.
5. Confirm the selected topology on independent runs and checkpoint recovery; distinguish faster sampling from better learning at matched samples and wall time.

## Checks and failure handling

- Multi-agent episodes and agent steps differ from environment steps. A scaling change can alter the effective optimization experiment through policy lag or batch composition.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A bounded RL scaling study with semantic equivalence checks and recovery evidence. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
