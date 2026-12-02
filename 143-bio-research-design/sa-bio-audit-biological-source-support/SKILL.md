---
name: sa-bio-audit-biological-source-support
description: "Use when you need to select documented biological methods without overstating archive coverage."
---

# Audit biological source support

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect source provenance, component pins and exact retained definitions for the selected operation.
2. Select method definitions, API implementations and worked examples that explicitly define the task operation and its biological assumptions.
3. Check whether required equations, input conventions, dependencies and complete examples are actually retained.
4. Choose the operation with explicit retained inputs, equations or signature, conventions and outputs; verify it on a tiny fixture.
5. Record source inspection, syntax/API execution and biological validation as separate evidence states.

## Checks and failure handling

- Use MuData for the data-model context, tskit for documented metadata/interval operations and cyvcf2 for its retained reader/writer examples.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A task-specific documented-operation and verification record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
