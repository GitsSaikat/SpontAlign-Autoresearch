---
name: sa-bio-audit-protein-identification
description: "Use when you need to evaluate molecular identification and false-discovery claims."
---

# Audit peptide and protein identification

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define sequence/search database, modifications, acquisition mode and identification level.
2. Inspect search/scoring and decoy or other error-control assumptions from supplied evidence.
3. Separate spectrum, peptide, protein-group and experiment-wide error rates and shared-peptide ambiguity.
4. Audit selection, database changes, contamination and condition-specific identification bias.
5. Report supported identities and keep uncertain assignments separate from quantification and mechanism.

## Checks and failure handling

- A controlled spectrum-level false-discovery rate does not automatically control protein-level or downstream biological errors.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An identification-level evidence audit and unresolved protein groups. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
