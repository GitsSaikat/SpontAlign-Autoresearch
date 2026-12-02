---
name: sa-phy-verify-physical-reference-cases
description: "Use when you need to check physics calculations against independent analytic or tiny numerical references."
---

# Verify physical reference cases

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the claim, units, model assumptions and numerical acceptance criteria before checking.
2. Construct independently expressed analytic, manufactured or hand-computable reference cases.
3. Test conservation, normalization, symmetry, bounds and limiting behavior where applicable.
4. Compare implementations while recording shared algorithms, libraries and source assumptions.
5. Trace discrepancies to the first mathematical, convention or numerical mismatch and preserve failures.

## Checks and failure handling

- A reference-case pass validates the tested conditional calculation, not an entire solver or physical theory.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A replayable reference dossier with independent checks and explicit scope. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
