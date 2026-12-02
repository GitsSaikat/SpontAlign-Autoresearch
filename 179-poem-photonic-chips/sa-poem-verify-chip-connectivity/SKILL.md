---
name: sa-poem-verify-chip-connectivity
description: "Use when you need to verify photonic chip connectivity."
---

# Verify photonic chip connectivity

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the intended optical/electrical connectivity and port semantics.
2. Recover component instances, transformations, routing and layer roles from the retained definitions.
3. Compare an extracted connection structure with a hand-checked small circuit.
4. Challenge reversed ports, missing connections, crossing interpretations and hierarchy boundaries.
5. Freeze a connectivity-checked layout/netlist pair before using circuit-level predictions.

## Checks and failure handling

- Geometric proximity does not establish a valid optical connection or compatible port mode.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A versioned layout, circuit or interface artifact linked to its physical assumptions and verification evidence. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
