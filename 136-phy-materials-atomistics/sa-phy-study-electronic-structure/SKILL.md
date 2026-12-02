---
name: sa-phy-study-electronic-structure
description: "Use when you need to compare electronic-structure predictions under controlled approximation and convergence."
---

# Study electronic structure

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define structure, composition, spin, charge, boundaries, exchange-correlation and pseudopotential/PAW identities.
2. Check supported basis, occupations, SCF settings and input dependencies on a tiny reference.
3. Converge basis/grid, k-points, SCF and geometry separately for the target observable.
4. Compare calibration/reference outputs and untargeted properties with approximation sensitivity.
5. Distinguish a converged electronic calculation from validated material prediction and preserve failed electronic/structural states.

## Checks and failure handling

- Published reference output is not a run performed here. A small SCF residual does not resolve functional, pseudopotential or k-point error.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

An electronic-structure dossier with input identities and observable-level convergence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
