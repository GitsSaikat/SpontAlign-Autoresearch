---
name: sa-develop-cuda-python-kernels
description: "Use when you need to develop and validate a bounded CUDA kernel experiment."
---

# Develop CUDA Python kernels

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the operator, reference result, shapes, dtypes, target device and the bottleneck a custom kernel could change.
2. Read the retained Program, launch, stream and buffer examples; implement the smallest compatible operation and make ownership and lifetimes explicit.
3. Check zero/small/non-divisible sizes, indexing bounds, aliasing and stream dependencies against the reference before optimizing.
4. Vary one launch or transfer choice at a time within a fixed candidate budget; separate compilation, warm-up, transfers and synchronized execution.
5. Retest the selected configuration on held-out shapes and report numerical agreement, end-to-end cost and the mechanism explaining any improvement.

## Checks and failure handling

- Host callbacks, asynchronous copies and stream completion must preserve buffer lifetimes. A fast isolated kernel can lose its advantage after compilation or transfers.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A reproducible kernel experiment, correctness record and measured latency/memory comparison. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
