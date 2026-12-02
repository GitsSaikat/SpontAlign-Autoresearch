---
name: sa-qkd-run-numerical-security
description: "Use when you need to evaluate a protocol with OpenQKDsecurity while preserving bound direction and feasibility."
---

# Run numerical QKD security analysis

## Inputs and scope

Preset, constraints or experimental frequencies, solver stack, and numerical tolerances. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map preset, Description, Channel, Key Rate, Math Solver, and Optimizer to the actual mathematical problem.
2. Validate states, POVMs, key maps, announcements, normalization, and feasible constraints before solving.
3. Run a small known preset; retain solver status, residuals, lower/upper certificates, tolerances, and dependency versions.
4. Separate loose optimization used for search from the stricter final lower-bound evaluation of frozen parameters.
5. Perturb input frequencies and solver tolerances; compare independent analytic limits and report unresolved feasibility or precision failures.

## Checks and failure handling

- A primal approximate solution is not automatically a certified security lower bound.
- If MATLAB/CVX/QETLAB or a required solver is unavailable, mark execution unperformed.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Versioned preset, constraint audit, actual solver evidence when available, and certified-or-unresolved bound. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
