---
name: sa-poem-interpret-photon-timing-records
description: "Use when you need to interpret photon timing records."
---

# Interpret photon timing records

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the timing observable and identify the exact device or file record format.
2. Read timestamp, microtime, channel, overflow and reference-clock conventions from retained definitions.
3. Decode a tiny known or synthetic record sequence before processing a long acquisition.
4. Check ordering, time units, channel mapping and conversion round-trips.
5. Preserve original records and verify the derived timing quantity on independent data.

## Checks and failure handling

- Incorrect overflow or macrotime/microtime interpretation can create apparent physical timing effects.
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
