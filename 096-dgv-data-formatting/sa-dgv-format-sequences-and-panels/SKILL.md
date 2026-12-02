---
name: sa-dgv-format-sequences-and-panels
description: "Use when you need to preserve entity and time semantics when formatting repeated observations."
---

# Format sequential and panel datasets

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare entity keys, observation time, event time, availability time and sequence boundaries.
2. Parse timestamps and deduplicate only under an explicit event/record identity rule.
3. Order within entities, record ties and distinguish absent periods from observed zero outcomes.
4. Build long/wide or nested sequence representations with a reversible key/time map.
5. Verify boundary cases involving duplicate times, timezone changes, new entities and incomplete histories.

## Checks and failure handling

- Resorting or filling a sequence may introduce future information or fabricated observations; mark derived periods explicitly.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A sequence/panel schema, order/tie policy and checked format conversions. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
