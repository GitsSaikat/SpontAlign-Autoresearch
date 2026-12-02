---
name: sa-qkd-audit-source-environment
description: "Use when you need to resolve documentation, API, dependency, and backend applicability before QKD execution."
---

# Audit QKD sources and environments

## Inputs and scope

Supplied source snapshots, installed environment, and intended scientific task. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Read snapshot commits, selected method definitions, source terms and the original equations or figures used in the analysis.
2. Map the task to TNO, OpenQKDsecurity, SeQUeNCe, QKDNetSim, or QOSST without assuming they implement the same semantics.
3. Inspect installed versions and signatures; resolve discrepancies using version-matched official documentation.
4. Run a tiny known-answer or limiting-case check and save the environment and actual output.
5. Mark absent MATLAB/solver, ns-3, hardware, or unreleased modules as unexecuted and preserve a reproducible recipe instead of claiming success.

## Checks and failure handling

- Collected Python docstrings do not include implementation bodies or prove algorithm correctness.
- Documentation collection is not proof of package installation or complete protocol support.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Capability/version matrix, source limits, smoke-test evidence, and precise unresolved dependencies. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
