---
name: sa-poem-audit-optical-power-budgets
description: "Use when you need to audit optical power and passivity budgets."
---

# Audit optical power and passivity budgets

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define a complete steady-state passive power budget with a common incident reference.
2. Record independently obtained outgoing channels and absorption in consistent power units.
3. Run `python scripts/check_optical_power.py <record.json>` from this skill folder only when its regime, completeness and power-normalization assumptions hold.
4. Inspect missing channels, monitor orientation, material signs and convergence when the balance fails.
5. Confirm the claimed efficiency with independent monitors or another applicable calculation.

## Checks and failure handling

- The helper checks arithmetic under declared assumptions; it does not prove that channels were measured completely or that a transient/active system is passive.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A device calculation and validation record with the relevant numerical convergence and observable definitions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)

- [Power-budget auditor](scripts/check_optical_power.py)
- [Power-budget record](templates/power-budget.json)
