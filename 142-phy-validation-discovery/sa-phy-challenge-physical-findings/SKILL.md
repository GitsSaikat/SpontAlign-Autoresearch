---
name: sa-phy-challenge-physical-findings
description: "Use when you need to attempt to refute a preferred physical mechanism or discovery claim."
---

# Challenge physical findings

## Inputs and scope

Recover the physical question, existing evidence, models, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the physics scientific contract](references/phy-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define which explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the strongest current claim and credible numerical, measurement and physical alternatives.
2. Choose targeted symmetry, parameter, boundary, calibration or negative-control tests that separate them.
3. Inspect raw data and full candidate history, including exclusions and failed configurations.
4. Quantify whether the claimed effect exceeds supported uncertainty and practical resolution.
5. Narrow or reject the claim when warranted and select one decisive follow-up.

## Checks and failure handling

- A battery of weak checks cannot replace a discriminating test. Preserve contrary evidence instead of tuning it away.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and numerical budgets; allow at most two diagnosed retries per new configuration. Retain failed, adverse and inconclusive results and record amendments.
- Separate source/API correctness, numerical verification, physical-model adequacy and independent experimental confirmation. Check units, conventions, relevant limits and the uncertainty attached to the claim.

## Deliverable

A falsification ledger with claim changes and next evidence. Save actual commands, versions, resources, raw evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Physical study record](templates/study-record.json)
- [Physical model and error budget](templates/physical-model.json)
