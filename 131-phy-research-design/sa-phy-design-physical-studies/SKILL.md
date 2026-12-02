---
name: sa-phy-design-physical-studies
description: "Use when you need to freeze an informative physics experiment or simulation protocol."
---

# Design bounded physical studies

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the hypothesis, independent units, primary observable, practical effect scale and resource budget.
2. Choose controls, parameter ranges, measurement or simulation design and reference cases before confirmation.
3. Assess identifiability, expected precision and relevant numerical/measurement uncertainty on a tiny pilot.
4. Freeze analysis, exclusions, multiplicity, refinement rules, stopping and protected confirmation inputs.
5. Record amendments and execute one bounded main attempt with diagnosed retries rather than open-ended tuning.

## Checks and failure handling

- Repeat samples from one trajectory, device or selected model may not be independent physical evidence.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A prespecified local protocol, feasibility pilot and finite execution plan. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
