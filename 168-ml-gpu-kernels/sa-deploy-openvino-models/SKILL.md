---
name: sa-deploy-openvino-models
description: "Use when you need to evaluate an OpenVINO deployment under matched accuracy and resource requirements."
---

# Deploy OpenVINO models

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Freeze the model revision, representative inputs, preprocessing contract, target device and acceptable output changes.
2. Choose the retained conversion/torch.compile or inference operation compatible with the installed components; verify one tiny input.
3. Check layout, color order, normalization, dynamic shapes and output semantics against the original model.
4. Benchmark initialization, compilation and steady-state inference separately with the stated batching, precision and concurrency.
5. Confirm accuracy and latency on protected representative cases after selecting a configuration; retain the deployment identity and next discriminating check.

## Checks and failure handling

- Preserve preprocessing and shape semantics across conversion. Compare throughput and tail latency under the same workload rather than inferring speed from precision alone.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A reproducible deployment, parity audit and hardware-specific accuracy/performance record. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
