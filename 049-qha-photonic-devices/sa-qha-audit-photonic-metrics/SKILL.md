---
name: sa-qha-audit-photonic-metrics
description: "Use when you need to verify optical and quantum performance claims with consistent normalization and conditioning."
---

# Audit quantum photonic metrics

## Inputs and scope

Transmission spectra, resonance fits, coincidence/count data or synthetic quantum outputs, and uncertainties. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reference planes, input flux, loaded/intrinsic/external Q, bandwidth, and conditional event selection.
2. Separate classical S-parameter/efficiency evidence from quantum-state or photon-statistics evidence.
3. Check spectral resolution, background subtraction, detector corrections and fitting identifiability.
4. Propagate uncertainties and account for rejected trials, multiphoton/loss events and resource use.
5. Test a known-limit and a misleading high-conditional-score example before comparing designs.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- Q definitions and linewidth units need explicit angular/cyclic conventions.
- A high conditional fidelity cannot be reported as unconditional architecture success.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Metric/conditioning audit, uncertainty, counterexamples, and supported claim scope. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
