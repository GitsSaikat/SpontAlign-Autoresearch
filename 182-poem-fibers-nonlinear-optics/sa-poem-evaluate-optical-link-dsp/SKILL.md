---
name: sa-poem-evaluate-optical-link-dsp
description: "Use when you need to evaluate optical-link models and receiver DSP."
---

# Evaluate optical-link models and receiver DSP

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the transmitted information, receiver assumptions and link-performance decision.
2. Align launch power, channel, sampling, polarization and receiver conventions in the documented workflow.
3. Verify a simple linear channel before nonlinear or multichannel transmission.
4. Compare matched receiver/DSP conditions while separating training, synchronization and evaluation data.
5. Evaluate fresh noise and symbol realizations and report the exact metric and denominator used.

## Checks and failure handling

- Receiver adaptation or synchronization using evaluation labels can inflate apparent communication performance.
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
