---
name: sa-accelerate-array-computations
description: "Use when you need to test whether CuPy array operations improve a numerical workload."
---

# Accelerate array computations

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the scientific observable, CPU reference, representative array shapes and precision/error budget.
2. Keep a tiny fixture on the device and choose the retained array, stream or map/reduce operation that matches the computation.
3. Compare outputs for edge shapes, reductions, non-contiguous inputs and the declared numerical tolerances.
4. Measure allocation, host/device copies and synchronized compute separately; compare an end-to-end baseline with identical inputs.
5. Challenge the result across sizes, repeat runs and precision choices; retain the simplest configuration whose scientific outputs and resource gains hold.

## Checks and failure handling

- Count implicit transfers and temporary allocations. Reduction order and precision can change numerical results; evaluate the actual observable.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

An array-acceleration study with equivalence checks and a reproducible timing breakdown. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
