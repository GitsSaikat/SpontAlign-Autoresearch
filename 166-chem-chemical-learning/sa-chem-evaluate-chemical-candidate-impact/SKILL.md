---
name: sa-chem-evaluate-chemical-candidate-impact
description: "Use when you need to compare chemical candidates using measured usefulness and human/environmental consequences."
---

# Evaluate chemical candidate impact

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define intended function, baseline, stakeholders, deployment context and decision-relevant outcomes.
2. Compare efficacy/performance with selectivity, material/energy demand, durability, cost and relevant hazard/exposure evidence.
3. Keep measured outcomes, model predictions and assumed impact weights separate.
4. Assess lifecycle boundaries, scale-up, uncertainty and adverse tradeoffs without selecting only favorable proxies.
5. Prioritize one next test that could change the candidate decision and preserve negative or inconclusive findings.

## Checks and failure handling

- Higher predicted performance or yield does not establish sustainability, safety, scalability or public benefit.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A transparent candidate/impact comparison and decisive evidence priority. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
