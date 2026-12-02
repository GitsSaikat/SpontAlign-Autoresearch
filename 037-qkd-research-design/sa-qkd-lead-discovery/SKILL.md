---
name: sa-qkd-lead-discovery
description: "Use when you need to carry a broad QKD question through a bounded scientific investigation."
---

# Lead QKD discovery

## Inputs and scope

Research aim, existing evidence, permitted data and compute; infer routine implementation choices. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover actual project state. Identify whether the question concerns security, physical implementation, finite-key performance, postprocessing, or network service.
2. Form competing explanations, including a unit error, changed trust assumption, calibration drift, or selection bias; predict observations that distinguish them.
3. Choose the smallest discriminating study. Freeze the protocol, attack model, basis/intensity choices, measurement definition, security budget, metric denominator, controls, and stopping rule.
4. Route by public skill names to model checks, proof obligations, inference, execution, and validation. Run tiny exact checks before parameter searches.
5. Execute within budget, preserve failed/aborted runs, and inspect why the effect occurs. Separate observed error rates and matching keys from secrecy evidence.
6. Challenge the favored explanation, seek fresh confirmation and relevant primary literature, then conclude, revise, or stop with a resumable handoff.

## Checks and failure handling

- A simulator output or positive key-rate number is not an end-to-end security certificate.
- A discovery claim needs independent evidence and a novelty check.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Question and hypothesis ledger, locked study, proof/assumption map, measured results, counterevidence, scoped finding, and next decision. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Independent tiny QKD references](scripts/qkd_reference.py)
- [Bounded synthetic BB84 pilot](scripts/run_bb84_pilot.py)
- [Optional TNO and SeQUeNCe smoke checks](scripts/check_qkd_backends.py)
- [QKD specialist task routing](references/skill-routing.md)
