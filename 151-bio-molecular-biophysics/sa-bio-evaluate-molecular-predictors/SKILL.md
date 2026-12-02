---
name: sa-bio-evaluate-molecular-predictors
description: "Use when you need to test biological compound models on realistic held-out chemical data."
---

# Evaluate molecular predictors

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define assay endpoint, population, label quality and intended chemical/generalization domain.
2. Audit duplicate compounds, scaffolds, assay batches and time before choosing a realistic split.
3. Fit featurization and models within development data, comparing simple baselines under matched budgets.
4. Evaluate held-out discrimination/regression, calibration, uncertainty and failure cases by chemical domain.
5. Freeze candidate and prospective assay validation before claiming biological usefulness or mechanism.

## Checks and failure handling

- A random molecule split can leak scaffold and assay information. Predictive accuracy does not establish causal activity or clinical benefit.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A leakage-aware predictor evaluation and applicability-domain record. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
