---
name: sa-qha-search-circuit-topologies
description: "Use when you need to explore circuit topologies under physical, numerical, and fabrication constraints."
---

# Search superconducting circuit structures

## Inputs and scope

Allowed elements/topologies, desired spectra/couplings/noise robustness, and search budget. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define an admissible graph family, symmetry and equivalence rules, parameter bounds, and process constraints.
2. State competing design mechanisms and an objective that includes leakage/noise/cost rather than one favorable frequency.
3. Reject singular or unphysical circuits using tiny algebraic and convergence checks before optimization.
4. Use bounded SQcircuit or independent search, retaining all candidates, failed solves, and numerical validity flags.
5. Freeze promising structures and confirm with stricter bases, new perturbations, a stronger comparator, and a novelty check.

## Checks and failure handling

- Equivalent graphs or changed coordinate choices are not distinct discoveries.
- A search can exploit a cutoff or omitted loss channel; test that explanation first.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Search space/protocol, candidate lineage, validity filters, and independently checked promising designs. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
