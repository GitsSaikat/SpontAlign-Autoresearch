---
name: sa-bio-challenge-molecular-simulation-claims
description: "Use when you need to separate numerical sampling evidence from biological mechanism."
---

# Challenge molecular simulation claims

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover selected observable, model choices, trajectories and all exploratory searches.
2. Partition numerical integration, finite sampling, force-field, starting structure and assay/model uncertainties.
3. Challenge the claim with independent starts, relevant controls and justified alternative assumptions.
4. Compare to independent experimental observables without tuning every discrepancy away.
5. Report the strongest supported conditional prediction and one study that could refute the mechanism.

## Checks and failure handling

- Agreement after fitting to the same experiment is calibration, not independent biological validation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An error/model discrepancy audit and bounded confirmation plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
