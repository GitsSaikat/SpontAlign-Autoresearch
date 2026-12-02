---
name: sa-phy-test-plasma-instabilities
description: "Use when you need to discriminate plasma wave or instability mechanisms."
---

# Test plasma instabilities and dispersion

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define equilibrium, distribution/closure assumptions, perturbation spectrum and predicted dispersion/growth.
2. Derive or inspect the applicable linear relation and parameter regime.
3. Check frequency/growth extraction on a known synthetic signal and physical normalization.
4. Vary perturbation, domain, resolution and initial noise to separate physical from numerical modes.
5. Test untouched parameter predictions and distinguish linear onset from nonlinear saturation claims.

## Checks and failure handling

- A fitted exponential over a chosen short interval need not identify an instability. Aliasing, transient response and mode mixing require targeted checks.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A dispersion/growth mechanism study with extraction and numerical-artifact tests. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
