---
name: sa-cc-reproduce-complexity-results
description: "Use when you need to reconstruct a theorem or analyzer result before extending it."
---

# Reproduce published complexity results

## Inputs and scope

Primary claim, source artifacts, dependency versions, original definitions and execution constraints. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the exact theorem statement, input suite, version and resource convention from primary artifacts.
2. Recreate an isolated environment and verify hashes without silently upgrading dependencies.
3. Replay a minimal case and then the supported full proof or analysis under recorded limits.
4. Compare assumptions, outputs and failure conditions rather than accepting matching headline notation.
5. Document deviations and classify successful reproduction, partial reproduction, contradiction or blocked execution.

## Checks and failure handling

- Copied proof text without a successful compatible build remains unexecuted.
- Missing dependencies are not evidence that the original theorem is false.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A reproduction dossier with artifact versions, actual logs, deviations and extension-ready obligations. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
