---
name: sa-mlt-pin-compatible-proof-tools
description: "Use when you need to construct an isolated compatible proof environment from heterogeneous Lean and other assistant references."
---

# Pin compatible proof tools

## Inputs and scope

Target proof, existing project locks, chosen interface and allowed installation scope. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect each supplied or installed toolchain and dependency requirement.
2. Choose one coherent Lean/mathlib revision and compatible Aesop/search/interface versions; use separate environments for incompatible alternatives.
3. Record that the supplied mathlib/Aesop/LeanSearchClient target 4.36.0-rc2, Pantograph 4.35.0, SciLean 4.28.0-rc1 and LeanDojo 4.20.0; verify requirements before any execution.
4. Build a minimal import and proof-state round trip without modifying unrelated domain environments.
5. Report actual build status and a compatibility matrix; never infer interoperability from separate successful imports.

## Checks and failure handling

- Documentation commits do not supply a complete dependency lock.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A pinned environment plan, successful smoke check or precise blocker, and unchanged prior locks. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
