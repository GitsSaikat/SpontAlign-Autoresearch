---
name: sa-phy-solve-physical-eigenproblems
description: "Use when you need to calculate and track physically meaningful eigenmodes."
---

# Solve physical eigenproblems

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify operator/domain, inner product, boundary conditions and generalized mass matrix where applicable.
2. Choose documented spectral targeting and eigensolvers and normalize modes physically.
3. Check residuals, orthogonality/biorthogonality as applicable and tractable spectra.
4. Track modes across refinement/parameters using overlaps or symmetry rather than eigenvalue order alone.
5. Distinguish truncation, spectral pollution, degeneracy and true physical mode changes.

## Checks and failure handling

- An eigenvalue residual alone does not certify continuum accuracy or correct mode identification.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A mode-resolved spectrum with normalization, tracking and refinement checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
