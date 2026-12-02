---
name: sa-bio-test-biological-network-explanations
description: "Use when you need to challenge inferred regulatory or metabolic networks with discriminating evidence."
---

# Test biological network explanations

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define nodes, edges, context and whether connections represent measurement, prior knowledge or inferred influence.
2. Construct rival networks capable of matching the observed data under explicit assumptions.
3. Derive perturbation, timing or context predictions that distinguish topology or interaction signs.
4. Assess identifiability and robustness to hidden nodes, measurement error and selection.
5. Choose an independently evaluable test and retain unresolved equivalence classes of mechanisms.

## Checks and failure handling

- Network connectivity, centrality or predictive fit alone does not identify a causal biological regulator.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A rival-network analysis and bounded mechanism test. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
