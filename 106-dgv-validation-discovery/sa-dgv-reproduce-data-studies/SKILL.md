---
name: sa-dgv-reproduce-data-studies
description: "Use when you need to replay a data study from preserved sources and explicit computational identities."
---

# Reproduce generation and analysis studies

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover data snapshots, licenses/access, source versions, prompts, fitted artifacts and prior decisions.
2. Verify the chosen environment and supported callable definitions without silent upgrades.
3. Replay deterministic formatting and small stochastic generation checks with recorded settings.
4. Run the authorized analysis and reconcile outputs using declared tolerances and sampling variability.
5. Preserve actual logs, failures and divergences and save a resumable handoff.

## Checks and failure handling

- Exact byte reproduction and statistical reproduction of a stochastic process are different criteria; declare the expected kind.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A replay manifest, execution log and output-reconciliation report. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
