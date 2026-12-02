---
name: sa-bio-construct-biochemical-models
description: "Use when you need to translate biological reaction hypotheses into explicit dynamical models."
---

# Construct biochemical models

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define species, compartments, interactions, biological context and measured outputs.
2. Write reaction rules or rate equations with units, initial conditions and parameter provenance.
3. Check stoichiometry, conservation, nonnegative states, limiting cases and observation mappings.
4. Compare the smallest plausible rival mechanism before adding unidentifiable complexity.
5. Validate a tiny analytic case and save equations, assumptions and a discriminating prediction.

## Checks and failure handling

- More reactions can improve fit while weakening identifiability and explanation. A plausible diagram is not a validated mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A mechanistic model contract and known-answer checks. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
