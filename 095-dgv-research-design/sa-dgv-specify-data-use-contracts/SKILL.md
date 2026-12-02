---
name: sa-dgv-specify-data-use-contracts
description: "Use when you need to define what generated or transformed data must mean and support."
---

# Specify scientific data-use contracts

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare intended use, target population, observation/inference units and scientific claims.
2. Specify variable meanings, units, identities, temporal availability, missingness and relational constraints.
3. Identify which relationships, subgroup properties and outcome definitions matter for the use.
4. Choose acceptance criteria with independent references and distinguish hard constraints from empirical quality targets.
5. Freeze the contract, input versions and evidence required before releasing an analysis artifact.

## Checks and failure handling

- Correct syntax does not establish the intended measurement or population interpretation.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A scientific data contract, acceptance criteria and source-to-use crosswalk. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
