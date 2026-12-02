---
name: sa-mlt-trace-proof-dependencies
description: "Use when you need to extract useful proof structure without confusing source tracing with theorem discovery."
---

# Trace proof data and dependencies

## Inputs and scope

Proof repository, selected theorem set, compatible tracing tool and data-use constraints. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect LeanDojo version support and obtain rendered API definitions when supplied RST contains only automodule stubs.
2. Trace a tiny supported repository and verify theorem, premise and tactic identifiers against source.
3. Build dependency records and distinguish direct imports, actual used premises and generated traces.
4. When constructing prover datasets, split by theorem families/dependencies to control leakage and preserve provenance.
5. Use traces to prioritize missing lemmas and proof patterns; report tracing failures separately from invalid mathematics.

## Checks and failure handling

- Proof data extraction does not itself propose a novel theorem.
- Tracing success on one toolchain does not establish compatibility with the main Lean project.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A provenance-linked dependency dataset or blocked extraction record and research implications. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
