---
name: sa-qec-map-literature-assumptions
description: "Use when you need to establish what prior QEC results actually assume and where a new study could be informative."
---

# Map QEC literature and assumptions

## Inputs and scope

Research question, candidate claims/code families, supplied documentation, and review scope. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify relevant primary papers and verified implementations; record search terms, source versions, and access dates.
2. Extract code parameters, locality/connectivity, noise and decoder assumptions, rate units, and measured versus proven statements.
3. Compare conditions before treating two results as contradictory or improved.
4. Map gaps to concrete studies that could change understanding rather than merely add another code-size point.
5. Mark novelty and theoretical coverage unverified when primary evidence is missing.

## Checks and failure handling

- API documentation supports implementation contracts, not proofs of thresholds or novelty.
- Resolve incomplete citations in the supplied LDPC text rather than inventing arXiv identifiers.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Literature/assumption matrix, verified references, unresolved contradictions, and testable gaps. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
