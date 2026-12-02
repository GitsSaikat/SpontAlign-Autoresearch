---
name: sa-chem-challenge-analytical-discoveries
description: "Use when you need to test whether an apparent chemical signal survives measurement and selection alternatives."
---

# Challenge analytical discoveries

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the selected signal, processing/search history, independent preparations and claimed chemical effect.
2. Construct artifact rivals involving contamination, drift, baseline, peak overlap or selected windows.
3. Run a bounded control/sensitivity comparison appropriate to the measurement mechanism.
4. Freeze candidate and test fresh preparations or an independently calibrated orthogonal method.
5. Retain adverse outcomes and revise the chemical claim or measurement model.

## Checks and failure handling

- A small residual or a peak surviving several selected filters cannot compensate for failed blanks or independent calibration.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An adversarial analytical audit and bounded confirmation plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
