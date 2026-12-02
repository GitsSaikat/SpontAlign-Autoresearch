---
name: sa-bio-design-biomolecular-simulations
description: "Use when you need to choose physically justified molecular simulations for a biological question."
---

# Design biomolecular simulations

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define molecular system, biological question, observable and an alternative explanation.
2. Specify structure, protonation, solvent, ions, force field, boundary conditions, ensemble and units.
3. Choose equilibration, integration, constraints, sampling and resource caps matched to the observable.
4. Verify a tiny supported setup through physical/numerical diagnostics before any main trajectory.
5. Freeze analysis, independent starts and convergence/stop criteria; record untested physical assumptions.

## Checks and failure handling

- A stable trajectory does not establish the force field, protonation state or biological relevance of the modeled system.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A simulation protocol with physical assumptions and observable-level validation. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
