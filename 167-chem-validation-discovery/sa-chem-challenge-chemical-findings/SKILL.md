---
name: sa-chem-challenge-chemical-findings
description: "Use when you need to test favorable chemical results against consequential competing explanations."
---

# Challenge chemical findings

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover selected claim, all candidate searches, raw evidence and chemical-state definitions.
2. Choose a decisive rival involving state mismatch, numerical error, sampling, calibration, transport or selection.
3. Run a bounded targeted control/sensitivity check that could overturn the preferred explanation.
4. Compare effect with the full uncertainty/model-discrepancy budget while retaining adverse outcomes.
5. Revise the claim or explanation and choose one next discriminating study.

## Checks and failure handling

- Many favorable robustness checks do not compensate for a failed decisive control or an unidentified comparison.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

An adversarial chemical evidence audit and revised conclusion. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
