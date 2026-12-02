---
name: sa-poem-validate-optical-gradients
description: "Use when you need to validate optical sensitivities and adjoints."
---

# Validate optical sensitivities and adjoints

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the physical objective, geometry parameters and derivative convention.
2. Implement the retained differentiable workflow at a small reference design.
3. Compare directional derivatives or bounded finite differences over a justified step range.
4. Inspect mesh changes, parameter constraints, numerical noise and objective normalization before trusting sensitivities.
5. Confirm a predicted local improvement with an independent forward evaluation.

## Checks and failure handling

- An optimizer consuming gradients successfully does not establish that the gradients describe the intended physical objective.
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
