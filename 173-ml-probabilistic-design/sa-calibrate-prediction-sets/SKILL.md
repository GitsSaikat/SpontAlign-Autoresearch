---
name: sa-calibrate-prediction-sets
description: "Use when you need to evaluate conformal prediction coverage and efficiency with MAPIE."
---

# Calibrate prediction sets

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the population, prediction unit, nominal coverage and decision cost of interval width or set size. State the exchangeability assumptions required by the chosen method.
2. Assign distinct training, conformalization and final test roles. Select preprocessing and the base estimator before examining final coverage.
3. Choose the retained split- or cross-conformal method and conformity score. Verify the finite-sample quantile rank, ties, score direction and extreme-coverage behavior on a small known-answer case.
4. Assess empirical coverage with uncertainty and interval width or set size jointly. Audit predeclared groups and shifts without converting marginal guarantees into pointwise claims.
5. Freeze every modeling and conformalization choice before independent evaluation. If adaptation is needed, create a new development cycle and retain the original assessment.

## Checks and failure handling

- Standard conformal guarantees are marginal under their assumptions. Data-adaptive width does not establish conditional coverage. Treat group-conditional procedures as separate methods with their stated assumptions, group definitions and calibration sizes.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A conformalization record, quantile check, independent coverage/efficiency assessment and appropriately scoped guarantee. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
