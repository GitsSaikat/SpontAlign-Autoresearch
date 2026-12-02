---
name: sa-poem-simulate-compact-optical-circuits
description: "Use when you need to simulate compact photonic circuits."
---

# Simulate compact photonic circuits

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the circuit-level observable and the device-model assumptions it depends on.
2. Compose documented compact models with explicit wavelength, port and phase conventions.
3. Verify a through path and a simple interferometer or filter before a large circuit.
4. Compare circuit behavior with device references and perturb model parameters within supported regimes.
5. Evaluate held-out operating conditions and report uncertainty inherited from component characterization.

## Checks and failure handling

- Circuit composition cannot recover scattering channels or physical effects omitted from the compact models.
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
