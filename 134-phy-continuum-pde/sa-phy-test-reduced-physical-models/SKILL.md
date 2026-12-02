---
name: sa-phy-test-reduced-physical-models
description: "Use when you need to evaluate whether a reduced model preserves the relevant physics."
---

# Test reduced physical models

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the full/reference model, reduced variables, approximations and target observable.
2. Derive closure or reduction assumptions and the scale regime where they should apply.
3. Calibrate only on development conditions and compare against tractable limits.
4. Evaluate untouched regimes, transients and interventions that distinguish closures.
5. Report where reduction succeeds, fails or changes the physical interpretation and choose the next discriminating condition.

## Checks and failure handling

- A fitted reduced model may reproduce training outputs while missing the mechanism or extrapolation regime.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A reduced/full comparison with regime-specific evidence and failure cases. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
