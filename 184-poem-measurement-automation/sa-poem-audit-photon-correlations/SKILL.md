---
name: sa-poem-audit-photon-correlations
description: "Use when you need to audit photon-correlation measurements."
---

# Audit photon-correlation measurements

## Inputs and scope

Recover the scientific question, prior evidence, available models/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/photonics-scientific-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). State the physical decision this study could change.

## Workflow

1. Define the correlation or histogram quantity, event selection and scientific comparison.
2. Match bin width, acquisition interval, channel definitions and normalization to retained examples.
3. Verify the processing on a simple synthetic or reference event stream.
4. Challenge background, timing offsets, dead-time-related assumptions and count-rate sensitivity where applicable.
5. Confirm on independent acquisitions and retain raw counts with the normalized statistic.

## Checks and failure handling

- A coincidence peak or dip requires a defined baseline and detector model before it supports a statement about photon statistics.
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
