---
name: sa-dgv-test-data-transformation-properties
description: "Use when you need to challenge transformations with generated valid and boundary inputs."
---

# Test data transformation properties

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define invariants such as conservation, idempotence, round-trip equivalence and order invariance where scientifically justified.
2. Construct small explicit examples and inspect the supplied Hypothesis definitions for the supported strategy/stateful interfaces.
3. Generate valid edge cases within a declared input domain and finite test budget.
4. Compare independent implementations or hand calculations and preserve failing inputs.
5. Minimize failures and turn them into regression cases before rerunning the affected analysis.

## Checks and failure handling

- A property must follow from intended semantics; row-order invariance is inappropriate for a sequence operation.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A property-based test plan, executed cases and minimized counterexamples. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
