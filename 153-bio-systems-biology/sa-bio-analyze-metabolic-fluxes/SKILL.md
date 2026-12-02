---
name: sa-bio-analyze-metabolic-fluxes
description: "Use when you need to interpret feasible metabolic behaviors under explicit biological constraints."
---

# Analyze metabolic fluxes

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define environmental bounds, objective, units and the biological observable.
2. Verify a tiny supported optimization and record feasibility, tolerance and solver provenance.
3. Compare alternate optima, flux ranges or documented sampling with fixed constraints.
4. Challenge objective choice, exchange bounds, reconstruction gaps and independent phenotype predictions.
5. Report conditional feasible behavior and the measurement needed to distinguish competing flux explanations.

## Checks and failure handling

- An optimal flux vector is not a measured flux distribution; objective-conditioned sampling does not establish biological probabilities.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A conditional flux analysis with alternate optima and model sensitivity. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
