---
name: sa-poem-bind-instruments-to-study-records
description: "Use when you need to bind optical instruments to study records."
---

# Bind optical instruments to study records

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the physical observable, authorized device identities and preapproved operating envelope.
2. Map documented resource sessions, settings and setpoints to a versioned measurement record.
3. Start with a mock or read-only identity/query check before enabling authorized measurements.
4. Record units, timing, calibration, failures and the exact setting/result association.
5. Verify repeat measurements and preserve raw data independently of the acquisition script.

## Checks and failure handling

- Do not infer permission for physical motion, laser emission or state-changing instrument commands from a request to inspect documentation.
- Verify units, constitutive assumptions, reference normalization and a small known-answer case before scaling. Separate numerical, parameter, measurement and model-form uncertainty.
- Keep development and independent confirmation distinct. Bound candidates and resources; preserve adverse, null and inconclusive results and the exact checks performed.

## Deliverable

An acquisition or analysis record with raw-data identities, calibration, device settings and actual checks. Save assumptions, source IDs, artifact identities, conventions, actual commands and outcomes, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Scientific study record](templates/study-record.json)
- [Physical convention record](templates/optical-conventions.json)
