---
name: sa-chem-separate-reaction-and-transport
description: "Use when you need to test whether observed chemical rates reflect intrinsic kinetics or transport."
---

# Separate reaction and transport

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define geometry, phases, flow/mixing, temperature gradients and the measured rate.
2. Compare reaction, diffusion, transfer and thermal time/length scales using stated parameters.
3. Construct intrinsic and transport-limited rivals that can match the leading observation.
4. Design a bounded condition or geometry comparison with matched chemical state and identifiable predictions.
5. Report the supported regime and avoid interpreting an apparent kinetic constant as intrinsic without evidence.

## Checks and failure handling

- Changes in stirring, particle size or temperature can alter several processes simultaneously; regime diagnostics require their assumptions.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A reaction/transport regime analysis and discriminating control plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
