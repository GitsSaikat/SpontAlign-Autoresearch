---
name: sa-develop-triton-kernels
description: "Use when you need to derive, validate and benchmark Triton kernels for measured research bottlenecks."
---

# Develop Triton kernels

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Profile the end-to-end workload and state the mathematical operation, shape, stride, dtype, device and numerical tolerance contract. Keep a trusted reference and target speedup metric.
2. Derive data movement, arithmetic intensity and numerical behavior before choosing a vector, fused reduction, layer normalization or persistent matrix-multiplication pattern.
3. Implement the smallest retained Triton pattern that addresses the measured bottleneck. Verify masked tails, non-power-of-two dimensions, strides and precision on tiny adversarial shapes.
4. Tune launch or layout choices on development shapes with bounded autotuning. Separate compilation and warm-up from synchronized repeated timing and report memory and end-to-end effects.
5. Freeze the selected kernel before held-out shape and device checks. Compare correctness and performance distributions with the reference, then ablate fusion or layout changes to test the optimization hypothesis.

## Checks and failure handling

- Use TMA, FP8, CLC and Gluon patterns only for the documented device and version prerequisites. Faster isolated timing does not prove an application gain; check backward behavior separately when training requires it.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A numerically validated kernel, supported-shape contract, reproducible timing study and end-to-end scientific assessment. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
