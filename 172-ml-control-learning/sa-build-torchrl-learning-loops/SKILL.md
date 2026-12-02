---
name: sa-build-torchrl-learning-loops
description: "Use when you need to construct and verify a TorchRL learning loop with explicit trajectory semantics."
---

# Build TorchRL learning loops

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the learning objective, behavior policy, trajectory units and a tiny known-transition environment.
2. Use retained collectors, TensorDict keys, objectives and replay definitions; make batch/time dimensions and policy versions explicit.
3. Check terminal/truncated transitions, recurrent is_init state, value targets and contiguous sequence sampling before optimization.
4. Run one bounded collection/update cycle and compare reference losses, gradients and weight synchronization.
5. Freeze the loop and independently evaluate the learned policy; diagnose changes in return against collection, target and optimization mechanisms.

## Checks and failure handling

- Flattening transitions changes the evidence available to recurrent losses. Preserve trajectory boundaries, bootstrap observations and collector-policy identity.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A checked learning loop, trajectory schema and reproducible objective/evaluation record. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
