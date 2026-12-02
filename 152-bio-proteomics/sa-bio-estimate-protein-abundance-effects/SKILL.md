---
name: sa-bio-estimate-protein-abundance-effects
description: "Use when you need to estimate biological protein changes with explicit measurement hierarchy."
---

# Estimate protein abundance effects

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define biological units, peptide/protein mapping, quantitative assay and target contrast.
2. Inspect normalization, feature summarization, missingness, detection limits and technical runs.
3. Fit an identifiable design preserving pairing and biological replication with justified uncertainty.
4. Challenge peptide aggregation, batch, censoring and multiple testing on prespecified comparisons.
5. Report protein-level effects and uncertainty separately from inferred pathway function.

## Checks and failure handling

- Missing peptide intensity may be censored or absent for technical reasons; arbitrary imputation can create differential abundance.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A biological-unit protein comparison and measurement-sensitivity report. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
