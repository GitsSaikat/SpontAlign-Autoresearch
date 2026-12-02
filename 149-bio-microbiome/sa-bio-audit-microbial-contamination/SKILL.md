---
name: sa-bio-audit-microbial-contamination
description: "Use when you need to distinguish microbial signal from sampling and laboratory contamination."
---

# Audit microbial contamination

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map specimens, extraction batches, reagent lots, controls, biomass and sample handling.
2. Compare candidate signals with blanks, controls, batch patterns and plausible host/environmental sources.
3. Assess how detection varies with biomass, sequencing depth and processing without assuming rare means contaminant.
4. Apply prespecified justified rules and retain both original and filtered community tables.
5. Report residual ambiguity and design an independent source or assay check for consequential claims.

## Checks and failure handling

- Removing all low-abundance taxa or all taxa seen in blanks can erase genuine biology; absence of controls limits attribution.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A contamination audit and sensitivity report with unresolved sources. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
