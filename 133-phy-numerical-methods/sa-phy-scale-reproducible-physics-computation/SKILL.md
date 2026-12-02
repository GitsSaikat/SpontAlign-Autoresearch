---
name: sa-phy-scale-reproducible-physics-computation
description: "Use when you need to scale physical calculations without changing scientific semantics."
---

# Scale reproducible physics computation

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define physical fields, coordinates, units, sampling, chunking and immutable input/output identities.
2. Establish a small serial/reference result before parallelism or compilation.
3. Validate communication, reduction order, random streams and tolerance-based equivalence across worker layouts.
4. Measure compilation, memory, I/O and steady-state compute separately under matched workloads.
5. Preserve restart/checkpoint lineage and report throughput only after scientific correctness gates pass.

## Checks and failure handling

- Floating-point reductions are not exactly associative. Faster execution or a readable HDF5 file does not establish physical equivalence.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A scalable calculation with schema, equivalence, resource and restart evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
