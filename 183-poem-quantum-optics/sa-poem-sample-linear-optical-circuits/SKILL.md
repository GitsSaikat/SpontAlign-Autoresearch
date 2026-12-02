---
name: sa-poem-sample-linear-optical-circuits
description: "Use when you need to sample linear-optical quantum circuits."
---

# Sample linear-optical quantum circuits

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the input photon state, circuit, measurement and sampling question.
2. Construct a documented small circuit with explicit mode and probability conventions.
3. Compare simple exact probabilities or small enumeration before a large sampling run.
4. Use independent samples and inspect normalization, event selection and simulator settings.
5. Confirm a circuit-level conclusion under held-out transformations or a compatible implementation.

## Checks and failure handling

- Sampling output alone does not establish a computational advantage or rule out a classical explanation.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A quantum-optical calculation with state conventions, convergence checks and appropriately scoped conclusions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
