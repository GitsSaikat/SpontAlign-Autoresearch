---
name: sa-dgv-run-metamorphic-data-studies
description: "Use when you need to test intended invariances when complete ground truth is unavailable."
---

# Run metamorphic data studies

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Derive valid transformations that should preserve or predictably change the scientific result.
2. Specify expected behavior for unit conversion, row permutation, identifier renaming or meaning-preserving text edits.
3. Apply each transformation to varied and boundary examples.
4. Compare actual outputs against the declared relation with justified tolerance.
5. Minimize failures and separate implementation bugs from invalid invariance assumptions.

## Checks and failure handling

- Negation, role changes and sequence reordering can change meaning; verify the semantic premise of every metamorphic test.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

An invariance specification, executed relation checks and minimized counterexamples. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
