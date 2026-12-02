---
name: sa-cc-crosscheck-analysis-results
description: "Use when you need to investigate agreement or disagreement between automatic analyses and independent arguments."
---

# Cross-check analyzer bounds and certificates

## Inputs and scope

Analyzer reports, original program, translations, resource definitions and proof artifacts. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Normalize input-size variables, arithmetic, charged resources and semantics across results.
2. Determine whether tools share backends or transformations; record correlated failure risks.
3. Compare statements mathematically rather than comparing printed strings; distinguish tightness from validity.
4. Replay any supported certificate with a compatible independent checker and record its coverage, or label checking unavailable.
5. Use a hand proof and tiny exact traces to diagnose disagreement and preserve unresolved conflicts.

## Checks and failure handling

- AProVE and KoAT can share backend reasoning, so agreement alone is not independent verification.
- Tighter does not mean sounder without a valid semantic transfer.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A cross-check matrix with scope, evidence independence, certificate status and resolution or open conflict. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
