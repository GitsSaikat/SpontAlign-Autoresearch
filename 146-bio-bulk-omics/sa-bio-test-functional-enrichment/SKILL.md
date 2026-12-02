---
name: sa-bio-test-functional-enrichment
description: "Use when you need to interpret gene sets with valid backgrounds and selection-aware inference."
---

# Test functional enrichment

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define gene identifiers, species, database/version, tested universe and the biological question.
2. Choose overrepresentation or ranked enrichment to match how genes and statistics were generated.
3. Preserve direction, duplicate mappings, set-size rules, dependence and the appropriate permutation unit.
4. Inspect multiple testing, redundant sets, selection sensitivity and robustness to credible backgrounds.
5. Report supported functional associations and a discriminating follow-up rather than declaring pathway activation.

## Checks and failure handling

- An enriched gene set can reflect cell composition or selection; an incorrect background universe can reverse the conclusion.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An enrichment report with universe, database provenance and interpretation scope. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
