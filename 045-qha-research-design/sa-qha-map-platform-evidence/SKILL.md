---
name: sa-qha-map-platform-evidence
description: "Use when you need to identify hardware research gaps under comparable physical and fabrication assumptions."
---

# Map platform evidence and novelty

## Inputs and scope

Target capability, candidate platforms/designs, primary literature, and available fabrication constraints. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Retrieve original methods, experimental conditions, design files, corrections, and source terms.
2. Map material/process stack, temperature, device count, model assumptions, coherence/control regime, and actual measurement versus simulation.
3. Align reported frequency/coupling/loss/fidelity/yield definitions before comparing claims.
4. Check existing designs and mechanisms that could explain the proposed novelty, recording incomplete coverage.
5. Choose a falsifiable research gap and the physical or mathematical evidence needed to resolve it.

## Checks and failure handling

- A new parameter setting or reproduced layout is not automatically a new architecture.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Comparable evidence table, verified references, novelty boundary, and informative research objective. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
