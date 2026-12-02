---
name: sa-mlt-reproduce-theory-results
description: "Use when you need to reconstruct a published ML theorem or numerical analysis before extending it."
---

# Reproduce theory results and artifacts

## Inputs and scope

Primary statement, source proofs, numerical scripts, commits and resource constraints. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the exact theorem and proof scope from primary artifacts.
2. Rebuild a minimal compatible environment without silently updating libraries.
3. Replay the smallest representative proof or solver instance and then the supported target.
4. Compare actual assumptions, numerical tolerances and outputs rather than headline rates alone.
5. Record deviations and classify reproduction as complete, partial, contradicted or blocked before proposing an extension.

## Checks and failure handling

- A README summary does not contain an executable proof.
- Missing dependencies do not refute the mathematical result.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A reproduction dossier with actual logs, dependency identities and extension-ready obligations. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
