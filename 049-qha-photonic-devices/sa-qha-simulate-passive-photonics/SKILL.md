---
name: sa-qha-simulate-passive-photonics
description: "Use when you need to model waveguides, cavities, and couplers with physically validated field calculations."
---

# Simulate passive photonic devices

## Inputs and scope

Photonic geometry/materials, wavelengths, polarizations, ports, and target response. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the Maxwell model, dispersion/loss, geometry and unit system, source normalization, and boundary assumptions.
2. Check a simple homogeneous/waveguide/cavity reference before a new Meep or supported field calculation.
3. Converge resolution, domain/PML, source bandwidth and run duration for the desired transmission or resonance.
4. Extract properly normalized complex mode amplitudes/S parameters and audit reflection/transmission/radiation/absorption balance.
5. Compare controlled geometry changes and uncertainty before interpreting a performance mechanism.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- A classical field solve alone does not model multiphoton statistics or single-photon source quality.
- Monitor placement and finite run time can imitate loss or a narrow resonance.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Field model, actual solve or unexecuted recipe, convergence/energy checks, and optical response. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
