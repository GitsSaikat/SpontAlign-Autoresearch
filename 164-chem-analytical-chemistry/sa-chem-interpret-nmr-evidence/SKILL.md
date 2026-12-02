---
name: sa-chem-interpret-nmr-evidence
description: "Use when you need to compare chemical structural hypotheses using calibrated NMR observations."
---

# Interpret NMR evidence

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define solvent, temperature, reference, nucleus, acquisition and candidate chemical structures.
2. Check processing, phase/baseline, chemical-shift units and quantitative acquisition assumptions.
3. Compare shifts, couplings, integrals and correlations against multiple structural/speciation hypotheses.
4. Inspect overlap, exchange, impurities and assignment uncertainty rather than choosing a single attractive match.
5. Propose a bounded orthogonal or additional spectral observation that distinguishes remaining candidates.

## Checks and failure handling

- A matching chemical shift or integrated peak alone rarely proves identity, purity or a unique structure.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An NMR hypothesis/assignment report and discriminating next observation. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
