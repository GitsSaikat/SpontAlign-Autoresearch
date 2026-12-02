---
name: sa-dgv-form-data-hypotheses
description: "Use when you need to derive testable hypotheses about how data generation changes scientific conclusions."
---

# Form hypotheses about data mechanisms

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the observation process, population and relationship the study must preserve.
2. Construct alternatives involving missingness, dependence, rare groups, labeling error and model misspecification.
3. Translate alternatives into distinct marginal, conditional, temporal and downstream predictions.
4. Choose diagnostic datasets and statistics that separate those predictions.
5. Update the mechanism ledger from observed discrepancies and preserve competing models with indistinguishable implications.

## Checks and failure handling

- Pairwise correlations can agree while conditional relationships or causal structure differ.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A mechanism/prediction table and a minimal discriminating experiment. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
