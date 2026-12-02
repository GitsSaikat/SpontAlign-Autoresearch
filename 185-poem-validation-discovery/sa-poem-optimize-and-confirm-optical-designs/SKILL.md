---
name: sa-poem-optimize-and-confirm-optical-designs
description: "Use when you need to optimize and confirm optical designs."
---

# Optimize and confirm optical designs

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. State the scientific design hypothesis, baseline, constraints and practical utility metric.
2. Bound the candidate budget and use a documented search or inverse-design method only after a gradient/reference check.
3. Keep development conditions separate from held-out wavelength, geometry or operating conditions.
4. Re-evaluate the chosen candidate with refined numerics and a compatible independent reference.
5. Freeze the design before confirmation and retain null, adverse and constraint-violating candidates in the record.

## Checks and failure handling

- Optimization can exploit numerical artifacts or a narrow development objective; confirmation requires fresh conditions.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A claim/evidence and validation record that distinguishes established findings, alternatives and proposed tests. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
