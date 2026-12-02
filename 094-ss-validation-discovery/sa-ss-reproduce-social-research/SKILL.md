---
name: sa-ss-reproduce-social-research
description: "Use when you need to make social research computationally and evidentially replayable."
---

# Reproduce social-science research workflows

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover input versions, access permissions, instrument versions and analysis decisions.
2. Restore a compatible recorded environment without silently upgrading APIs.
3. Build a targets graph for acquisition, harmonization, measurement, estimation and reporting with explicit seeds.
4. Replay a small path, then the authorized analysis, recording hashes and actual logs.
5. Compare outputs against frozen expectations and preserve changes due to source revisions or environment differences.

## Checks and failure handling

- For restricted inputs, provide schemas and synthetic test fixtures while preserving the original access boundary; distinguish replay from independent replication.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A reproducible workflow, version manifest, actual execution log and output comparison. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
