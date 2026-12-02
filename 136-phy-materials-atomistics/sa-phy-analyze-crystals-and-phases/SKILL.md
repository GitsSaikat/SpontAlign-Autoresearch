---
name: sa-phy-analyze-crystals-and-phases
description: "Use when you need to study structural and phase hypotheses with explicit reference states."
---

# Analyze crystals and phases

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define composition, lattice, symmetry tolerance, thermodynamic variables and reference states.
2. Validate structure transformations and periodic-image conventions on small inspected examples.
3. Compare phase/structure observables under consistent energy, pressure, composition and normalization.
4. Use supplied composition/energy tables for explicit stability comparisons and the retained structure interface for the structure operations it defines.
5. Challenge phase assignments with symmetry tolerance, finite-size/metastability and energetic or experimental evidence.

## Checks and failure handling

- A detected space group or relaxed geometry alone does not establish thermodynamic stability or a phase transition.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A structure/phase evidence map with reference-state and sensitivity checks. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
