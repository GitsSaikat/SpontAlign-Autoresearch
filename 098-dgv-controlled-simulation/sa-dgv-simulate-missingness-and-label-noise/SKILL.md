---
name: sa-dgv-simulate-missingness-and-label-noise
description: "Use when you need to challenge methods with controlled observation and annotation errors."
---

# Simulate missingness, selection and label error

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Keep a complete latent reference dataset and define the observation/label process separately.
2. Generate missingness, selection and label-noise mechanisms tied to observed or latent variables as declared.
3. Vary error severity, class imbalance and subgroup dependence without changing the underlying reference unexpectedly.
4. Evaluate correction/analysis methods against the known target across scenarios.
5. Preserve hidden truth for evaluator use and export only intended observed variables to the method.

## Checks and failure handling

- Do not give a correction method privileged access to latent variables unavailable in its intended use.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A controlled corruption benchmark, observed/reference separation and recovery analysis. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
