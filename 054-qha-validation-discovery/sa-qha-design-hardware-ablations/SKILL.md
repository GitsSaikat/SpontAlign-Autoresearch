---
name: sa-qha-design-hardware-ablations
description: "Use when you need to test why a hardware design or control change improves a scientific outcome."
---

# Design hardware mechanism ablations

## Inputs and scope

Candidate effect, comparator, competing physical/numerical explanations and intervention access. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map each explanation to a predicted physical scaling or controlled intervention.
2. Change one relevant factor while matching operating point, resources, model fidelity and uncertainty assumptions.
3. Check whether numerical refinement, boundary changes or state relabeling explain the apparent gain.
4. Evaluate all registered conditions and failures using the actual independent unit.
5. Confirm the favored mechanism on fresh parameters/data and state which alternatives remain observationally indistinguishable.

## Checks and failure handling

- Ablating a required physical effect can create an unfair or unphysical baseline.
- Nominal score changes do not establish causality or experimental realizability.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Discriminating ablation protocol, actual contrasts, counterevidence and mechanism conclusion. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
