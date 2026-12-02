---
name: sa-dgv-verify-data-contracts
description: "Use when you need to turn scientific data requirements into auditable checks."
---

# Verify executable data contracts

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Translate each contract requirement into an observable assertion or an empirical audit.
2. Implement type, domain, uniqueness, relation and cross-field checks using documented APIs.
3. Create known-valid and deliberately invalid tiny records for every high-impact rule.
4. Run validation without silently dropping failures and retain record-level reasons.
5. Separate schema failures, semantic discrepancies and empirical quality findings in the acceptance decision.

## Checks and failure handling

- Passing executable checks establishes only the encoded properties; keep measurement and scientific-use tests attached.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

An executable validation suite, failure ledger and evidence-based acceptance record. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
