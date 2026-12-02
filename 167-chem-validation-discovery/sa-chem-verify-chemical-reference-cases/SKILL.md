---
name: sa-chem-verify-chemical-reference-cases
description: "Use when you need to check calculations and chemical data operations before interpreting results."
---

# Verify chemical reference cases

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the exact computational claim and a tiny analytic, synthetic or trusted reference case.
2. Freeze inputs, expected invariants, units and justified tolerances before execution.
3. Run the supported case with actual commands, versions and raw outputs recorded.
4. Diagnose discrepancies through representation, numerical, API or physical-assumption differences within finite retry caps.
5. Report what was verified and which chemical/experimental validity obligations remain separate.

## Checks and failure handling

- A passed reference calculation validates a bounded operation, not the full model or a chemical discovery.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A known-answer execution record and evidence-level handoff. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
