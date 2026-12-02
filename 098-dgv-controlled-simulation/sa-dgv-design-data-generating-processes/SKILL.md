---
name: sa-dgv-design-data-generating-processes
description: "Use when you need to encode scientific assumptions in transparent simulated datasets."
---

# Design controlled data-generating processes

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify population variables, dependence graph, observation process and known target quantities.
2. Choose distributions and equations with interpretable parameters.
3. Generate small datasets and independently verify deterministic relationships and support.
4. Vary assumptions systematically, including competing mechanisms with similar marginals.
5. Record random seeds, parameter sets and analytic expectations for every simulated study.

## Checks and failure handling

- Known simulated truth follows the encoded process; preserve that distinction when comparing it with empirical observations.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A data-generating specification, known-answer references and parameterized simulation study. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
