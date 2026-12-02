---
name: sa-cc-select-proof-environment
description: "Use when you need to choose a proof ecosystem based on required theorems, semantics, and reproducible dependencies."
---

# Select and pin a proof environment

## Inputs and scope

Target theorem, existing code, allowed installation scope and tool availability. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose Lean/mathlib for applicable mathematical foundations, Coq complexity theory for its actual machine/reduction definitions, or Isabelle for supported cost/refinement frameworks.
2. Inspect exact source commits, compiler versions and dependency constraints; do not assume current Rocq accepts a legacy Coq project.
3. Create an isolated project lock without upgrading another domain environment.
4. Build an imported minimal theorem and record commands, logs, trust assumptions and missing dependencies.
5. Decide whether to reuse, bridge or explicitly leave an obligation unformalized; never claim cross-assistant proof transfer from similar syntax.

## Checks and failure handling

- Successful parsing is weaker than a clean proof build.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A pinned environment record and actual minimal build result or a precise blocked status. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
