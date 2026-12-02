---
name: sa-qkd-compare-protocol-trust
description: "Use when you need to compare prepare-and-measure, entanglement-based, MDI, and DI proposals under aligned assumptions."
---

# Compare protocol families fairly

## Inputs and scope

Candidate protocols, network topology, hardware assumptions, and security targets. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Write each protocol as states, measurements, announcements, accepted events, and raw-key map.
2. Identify which devices and nodes must be trusted and which theorem removes a particular trust assumption.
3. Align optical channel uses, detector counts, basis/success probabilities, finite-key resources, and distance definitions.
4. Determine which supplied backend can model which layer and where a new validated implementation or primary proof is required.
5. Report Pareto tradeoffs and a discriminating next study rather than a universal winner.

## Checks and failure handling

- Entanglement generation or Bell-pair fidelity alone does not certify a secret-key rate.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Trust/resource comparison, supported tooling map, and scientifically fair follow-up. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
