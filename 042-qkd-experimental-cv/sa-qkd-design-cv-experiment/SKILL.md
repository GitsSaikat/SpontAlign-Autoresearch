---
name: sa-qkd-design-cv-experiment
description: "Use when you need to translate a CV-QKD question into a calibrated, reproducible experimental plan."
---

# Design a CV-QKD experiment

## Inputs and scope

Hardware inventory or simulation model, modulation/detection scheme, accessible calibration data, and scientific aim. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the hypothesis and discriminate physical improvement from calibration or DSP effects.
2. Define quadrature/SNU conventions, optical/electrical topology, synchronization, pilot scheme, detector bandwidth, and clock.
3. Map required operations to QOSST core/alice/bob/hal/skr capabilities and mark unavailable/unreleased components.
4. Prespecify calibration, independent estimation blocks, controls, failure/abort gates, acquisition budget, and authorized hardware actions.
5. Start with offline/synthetic replay; proceed to real acquisition only within explicit hardware authorization and retain actual configuration/provenance.

## Checks and failure handling

- Documentation or a successful hardware import does not establish a completed experiment.
- Asymptotic experimental key-rate estimates must be labeled with their security regime.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Executable offline plan, hardware/calibration specification, controls, and permitted acquisition handoff. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
