---
name: sa-dgv-freeze-data-study
description: "Use when you need to protect confirmation integrity in iterative data research."
---

# Freeze generation and analysis protocols

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record hypotheses, source snapshots, generation/training data, primary metrics and meaningful thresholds.
2. Freeze formatting, feature fitting, prompts, model revisions, exclusions and subgroup families.
3. Protect person/entity/source/time partitions and evaluation labels from all tuning decisions.
4. Declare retries, stopping rules, sample budgets and handling of failed generations.
5. Hash the protocol and preserve dated amendments plus every completed candidate outcome.

## Checks and failure handling

- A new prompt, filter, feature set or generator selected after inspecting confirmation results creates a new exploratory branch.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A frozen protocol, provenance manifest and resumable experiment ledger. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
