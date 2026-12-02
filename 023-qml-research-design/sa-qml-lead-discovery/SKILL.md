---
name: sa-qml-lead-discovery
description: "Use when you need to coordinate an autonomous, evidence-driven QML investigation from a broad question or existing results."
---

# Lead QML discovery

## Inputs and scope

Scientific aim or existing project; infer reusable defaults and available compute from the environment. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the project state and actual outputs. Identify whether the question concerns classical data, quantum data, or learning quantum processes; do not assume a benchmark or algorithm.
2. Write competing explanations with different predicted observations. Search the supplied source index and relevant primary research; keep novelty unverified until compared with literature.
3. Choose the cheapest discriminating study and a matched classical/control model. Freeze encoding, data partitions, circuit family, outcomes, budgets, and stopping rules before running.
4. Route by skill name to data, models, optimization, execution, and noise workflows. First verify one small ideal circuit, then finite-shot behavior, then noise when relevant.
5. Execute one bounded cycle, inspect raw evidence and failures, and update the hypothesis ledger. Separate discovery data from a fresh confirmatory set.
6. Deepen, change direction, conclude, or pause according to evidence and remaining budget. Produce a resumable state and one next scientific decision, not an endless sequence of metric tweaks.

## Checks and failure handling

- Treat a null result, classical equivalence, or failed assumption as useful evidence.
- Do not infer quantum advantage from simulator accuracy or promise autonomous novelty.
- Do not schedule recurring work, spend on hardware, or access protected evaluation data merely because this skill is loaded.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Study state, locked protocol, competing-hypothesis ledger, actual run/evidence records, scoped findings, and next decision. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
- [Reference pilot](scripts/run_reference_pilot.py) — run a small NumPy circuit/control experiment with a frozen protocol.
- [Backend checks](scripts/check_qml_backends.py) — verify actual PennyLane, Aer, and Mitiq interfaces; missing packages return an unvalidated status.
