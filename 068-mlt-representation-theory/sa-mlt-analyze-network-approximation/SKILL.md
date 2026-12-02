---
name: sa-mlt-analyze-network-approximation
description: "Use when you need to formulate and investigate expressivity or approximation guarantees with correct target norms."
---

# Analyze neural-network approximation

## Inputs and scope

Architecture, activation, target function class, domain, error norm and resource constraints. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State approximation quantifiers and the topology/norm on a compact or otherwise specified domain.
2. Separate existence of a network from size, weight magnitude, constructive procedure and learnability.
3. Reuse an applicable theorem only after checking dimension, activation and target assumptions.
4. Study simple target functions and constructive approximants to expose a mechanism.
5. Bound finite-width/discretization effects separately and attach the primary proof or explicit derivation to each bound.

## Checks and failure handling

- Expressivity does not imply optimization or statistical success.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An approximation statement, construction/proof plan and explicit size/learning gaps. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
