---
name: sa-qha-model-quantum-optical-interfaces
description: "Use when you need to connect optical components to emitter, detector, and quantum-state dynamics."
---

# Model quantum-optical interfaces

## Inputs and scope

Validated optical response, source/emitter model, coupling/loss parameters, and measurement definition. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify the quantum degrees of freedom and justify reduction of fields to modes/rates or an input-output model.
2. Check frequency/linewidth normalization, vacuum/loss channels, state preparation, and detector efficiency/noise.
3. Build a tiny QuTiP or independent model and verify trace, positivity, probability normalization, and analytic limits.
4. Distinguish collection efficiency, brightness, indistinguishability, heralding, and conditional/unconditional fidelity.
5. Compare interventions with equal photon/resource accounting and validate assumptions using independent data or a higher-fidelity model.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- High optical transmission alone does not establish indistinguishable single photons.
- Postselection can improve conditional fidelity while reducing unconditional success.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Field-to-quantum interface, limiting-case checks, measurement/resource definitions, and validated predictions. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
