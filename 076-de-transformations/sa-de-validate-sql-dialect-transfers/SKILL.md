---
name: sa-de-validate-sql-dialect-transfers
description: "Use when you need to translate SQL while preserving null time type and aggregation semantics."
---

# Validate SQL dialect transfers

## Inputs and scope

Source/target dialects, SQL statements, schemas and expected outputs. Read [the research data engineering scientific contract](references/de-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Parse with explicit source dialect and inspect the expression tree.
2. Transpile only supported constructs and record every unsupported or rewritten operation.
3. Audit casts, integer division, identifiers, timestamps, null ordering and aggregation behavior.
4. Execute adversarial tiny cases on both supported engines or mark execution unavailable.
5. Compare canonicalized results with declared tolerances and preserve unresolved semantic differences.

## Checks and failure handling

- SQLGlot transpilation is not a semantic-equivalence proof.
- A syntactically valid query can change scientific results after transfer.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A dialect migration record, differential checks and unresolved operations. Separate source inspection, structural checks, exact reference checks, API smoke tests, external integration and independent scientific confirmation. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
