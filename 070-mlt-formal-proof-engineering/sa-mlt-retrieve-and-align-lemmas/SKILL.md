---
name: sa-mlt-retrieve-and-align-lemmas
description: "Use when you need to find reusable formal premises and verify their applicability to a learning-theory proof."
---

# Retrieve and align mathematical lemmas

## Inputs and scope

Current goal, local hypotheses, project version and relevant mathematical terminology. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Normalize the goal and identify its mathematical structure before searching.
2. Query LeanSearchClient or local indexes with several precise formulations and retain declaration identifiers.
3. Open actual definitions and theorem statements from the pinned environment.
4. Align types, norms, filters, side conditions and strength; compile a minimal application.
5. Record useful premises and failed matches; never invent a theorem name or treat a search snippet as a verified statement.

## Checks and failure handling

- Retrieval results can target another library revision.
- External search services require authorization before sending private statements or code.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A verified premise map and a compiled minimal application or a missing-lemma obligation. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
