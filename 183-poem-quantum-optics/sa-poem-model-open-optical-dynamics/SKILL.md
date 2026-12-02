---
name: sa-poem-model-open-optical-dynamics
description: "Use when you need to model open quantum-optical dynamics."
---

# Model open quantum-optical dynamics

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the optical system, measured observable and environmental assumptions.
2. Construct documented states, operators and a master-equation model with explicit units and tensor structure.
3. Check a small known-state or simple dynamical reference before a large Hilbert space.
4. Refine truncation and solver settings and inspect state normalization and applicable physical consistency.
5. Compare independent regimes or a simpler model before interpreting a quantum-optical mechanism.

## Checks and failure handling

- A numerically solved master equation validates neither its environmental assumptions nor an unmeasured physical mechanism.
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
