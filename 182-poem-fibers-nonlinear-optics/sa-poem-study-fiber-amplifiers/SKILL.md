---
name: sa-poem-study-fiber-amplifiers
description: "Use when you need to study fiber amplification and gain dynamics."
---

# Study fiber amplification and gain dynamics

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the gain, efficiency, noise or dynamic observable and a simple amplifier reference.
2. Specify pumps, signal/ASE channels, doping, mode overlaps and boundary conditions from retained definitions.
3. Verify a bounded steady-state or documented pulse case before a complex amplifier chain.
4. Challenge channel truncation, boundary assumptions and propagation or rate-equation settings.
5. Compare independent operating points and preserve distinctions between model-predicted and measured performance.

## Checks and failure handling

- An active amplifier requires pump and gain accounting; passive power-balance assumptions do not apply unchanged.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

A pulse, amplifier or optical-link study with explicit model terms, numerical controls and independent conditions. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
