---
name: sa-qha-audit-boundaries-materials
description: "Use when you need to test whether electromagnetic boundary and material choices preserve the intended device physics."
---

# Audit hardware boundaries and materials

## Inputs and scope

Material stack, superconducting/PEC assumptions, ports, open boundaries, and operating regime. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define physical conductors, finite thickness/kinetic inductance, substrate anisotropy, interfaces, and temperature assumptions.
2. Check boundary/port orientation, reference impedances/planes, grounding, and radiation/open-domain treatment.
3. Use limiting and deliberately wrong boundary fixtures to expose artificial confinement or missing return paths.
4. Sweep domain/PML/port/material choices within budget and quantify effect on target modes, S parameters, loss, and participation.
5. Justify the retained model and propagate uncertain material/interface parameters into the design comparison.

6. When the task uses the supplied photonics/optics methods, read [the documented extension](references/photonics-documented-scope.md) and [scientific extension](references/photonics-extension.md). Preserve the original scope, match physical conventions and use the selected definitions for a small discriminating check before scaling or claiming confirmation.

## Checks and failure handling

- PEC can be adequate for some frequencies while omitting the loss/kinetic effect being claimed.
- PML and absorbing-boundary support differ by solver/version; inspect actual capability.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Boundary/material contract, counterexamples, sensitivity and valid physical regime. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Photonics source excerpts](references/photonics-source-excerpts.json)
- [Photonics source-use record](references/photonics-source-use.json)
- [Photonics documented definitions](references/photonics-documented-definitions.json)
- [Photonics source attribution](references/photonics-source-attribution.json)
