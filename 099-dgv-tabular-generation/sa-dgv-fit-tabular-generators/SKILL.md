---
name: sa-dgv-fit-tabular-generators
description: "Use when you need to learn synthetic tables under an explicit scientific-use contract."
---

# Fit and compare tabular generators

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze real development/confirmation splits and identify categorical, numeric and outcome roles.
2. Choose simple statistical and learned generator baselines with comparable data and budgets.
3. Fit only development data and inspect training diagnostics and generated support.
4. Generate multiple recorded samples and assess hard constraints before distributional metrics.
5. Select on development utility/fidelity/privacy evidence and preserve all generator candidates.

## Checks and failure handling

- A generator trained on evaluation rows contaminates downstream confirmation even when its samples contain no exact duplicate.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A fitted-generator study, source/split lineage and complete candidate evaluation. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Task-specific operational record](templates/generator-run.json)
