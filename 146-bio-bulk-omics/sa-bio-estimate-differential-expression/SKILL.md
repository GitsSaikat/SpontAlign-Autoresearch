---
name: sa-bio-estimate-differential-expression
description: "Use when you need to estimate condition-dependent gene expression with biological replication."
---

# Estimate differential expression

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define biological units, comparison, assay input scale and an identifiable design matrix.
2. Filter and normalize with a justified count/precision model while preserving design covariates and paired structure.
3. Estimate dispersion or precision and fit declared contrasts, interactions and uncertainty.
4. Inspect outliers, mean-variance behavior, multiple testing and sensitivity to plausible processing choices.
5. Report effect sizes, uncertainty, independent-unit counts and genes supporting a prespecified biological question.

## Checks and failure handling

- TPM/log-transformed matrices cannot silently replace raw count inputs required by a chosen count-model workflow. Statistical detection is not mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A contrast-specific expression report and reproducible diagnostic record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
