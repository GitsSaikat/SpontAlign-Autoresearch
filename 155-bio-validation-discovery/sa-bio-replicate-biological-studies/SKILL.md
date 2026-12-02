---
name: sa-bio-replicate-biological-studies
description: "Use when you need to reproduce a biological analysis and assess independent replication."
---

# Replicate biological studies

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover original hypotheses, design, raw/processed data, code, exclusions and environment identities.
2. Reproduce the computational result before changing definitions where inputs and access permit.
3. Distinguish computational reproduction from new biological units, sites, times or assays.
4. Execute or plan a frozen independent comparison with matched estimand and justified transfer conditions.
5. Retain discrepancies and analyze biological/context differences without silently redefining success.

## Checks and failure handling

- Rerunning the same samples or changing random seeds is computational replication, not independent biological replication.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A reproduction/replication report with discrepancy and transfer analysis. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
