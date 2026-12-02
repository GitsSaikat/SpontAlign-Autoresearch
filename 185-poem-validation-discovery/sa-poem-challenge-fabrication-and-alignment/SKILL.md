---
name: sa-poem-challenge-fabrication-and-alignment
description: "Use when you need to challenge fabrication and alignment robustness."
---

# Challenge fabrication and alignment robustness

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the fabrication, alignment or material uncertainty relevant to deployment.
2. Distinguish measured tolerances from assumed scenario ranges and choose a simple robust baseline.
3. Propagate controlled perturbations through the retained geometry, circuit or field workflow.
4. Separate numerical, parametric and model-form uncertainty while inspecting adverse scenarios.
5. Confirm the selected design on fresh scenarios or measurements and preserve the assumptions behind robustness claims.

## Checks and failure handling

- Scenario robustness and measured manufacturing yield are different conclusions.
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
