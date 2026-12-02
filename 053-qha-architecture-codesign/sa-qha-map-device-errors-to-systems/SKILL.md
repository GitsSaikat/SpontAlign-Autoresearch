---
name: sa-qha-map-device-errors-to-systems
description: "Use when you need to translate device evidence into justified noise and resource inputs for architecture or QEC analysis."
---

# Map device errors to system studies

## Inputs and scope

Device/control error evidence, operation definitions, correlations/leakage, and target system model. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Distinguish microscopic loss, coherence, gate/process error, leakage, measurement error and correlated events.
2. Derive or justify the mapping and units rather than substituting T1 or average fidelity for every noise channel.
3. Verify a tiny operation/model limit and preserve uncertainty and state/time dependence.
4. Compare conclusions under plausible alternative mappings and include missing calibration/system effects.
5. Route to an available QEC/system skill by public name when warranted, labeling assumed inputs and avoiding threshold/fault-tolerance claims from device data alone.

## Checks and failure handling

- Coherence time or a single average gate fidelity does not specify a complete QEC noise model.
- Device-level simulation is not evidence of a logical error threshold.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Traceable device-to-error interface, alternative mappings, uncertainty and permissible system claims. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
