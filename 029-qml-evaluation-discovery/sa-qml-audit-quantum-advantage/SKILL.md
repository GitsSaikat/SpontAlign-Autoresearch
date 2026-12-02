---
name: sa-qml-audit-quantum-advantage
description: "Use when you need to evaluate whether a QML advantage claim is justified by its access model and evidence."
---

# Audit quantum advantage claims

## Inputs and scope

Proposed advantage claim, algorithms, classical competitors, resource ledger, scaling data, and theoretical sources. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify predictive, sample, memory, query, or computational advantage separately, with regime and tolerance.
2. Check oracle/data access assumptions and include loading, training, measurement, compilation, and mitigation costs.
3. Examine best relevant classical algorithms and classically equivalent feature representations.
4. Distinguish simulated correctness, empirical finite-size gains, scaling evidence, and formal asymptotic results.
5. Grade evidence strength and write the strongest supported statement plus a concrete falsifying comparison.

## Checks and failure handling

- Do not equate more entanglement, qubits, or better toy accuracy with quantum advantage.
- Unknown competitive classical performance means the advantage question remains open, not established.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Advantage-claim checklist, assumption/resource audit, classical challenges, and calibrated wording. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
