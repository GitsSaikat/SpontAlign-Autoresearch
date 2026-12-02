---
name: sa-dgv-generate-scientific-test-fixtures
description: "Use when you need to construct small data examples that exercise scientific edge cases."
---

# Generate deterministic research test fixtures

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive fixtures from schema and transformation contracts rather than plausible-looking records alone.
2. Build minimal cases for identifiers, nulls, categories, Unicode, time boundaries and relational cardinality.
3. Use supplied Faker fixture/provider resources for mock values and explicit constants for reproducible known-answer checks.
4. Attach expected invariants and hand-computed outputs to each case.
5. Preserve every minimized counterexample discovered by property or integration checks.

## Checks and failure handling

- Faker fixture data supports software testing; it does not reproduce a population distribution without a separately specified model.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A deterministic fixture set, expected outputs and counterexample registry. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
