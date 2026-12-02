---
name: sa-qha-design-photonic-circuits
description: "Use when you need to compose photonic components into layout and circuit models with consistent interfaces."
---

# Design quantum photonic circuits

## Inputs and scope

Component library/PDK, complex scattering models, optical paths, and quantum task. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define mode/polarization ordering, reference planes, phases, wavelength conventions, and loss ports.
2. Construct a bounded GDSFactory layout with validated ports and route lengths.
3. Compose component models and verify reciprocity/passivity/unitarity only where physically required.
4. Include fabrication phase/loss imbalance and compare desired interference against a matched baseline.
5. Check the bridge from classical transfer matrices to the quantum input/output model and identify missing detector/source physics.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- Different port phase conventions can change an apparent interference result.
- Lossless-unitary circuit models cannot represent discarded loss channels without a justified extension.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Layout/model correspondence, phase/port contract, conservation checks, and quantum-task limits. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
