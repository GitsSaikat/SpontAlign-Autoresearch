---
name: sa-bio-test-microbial-interactions
description: "Use when you need to develop testable ecological explanations from microbial associations."
---

# Test microbial interaction hypotheses

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the proposed ecological interaction, sampling times and environmental/host covariates.
2. Construct rivals involving compositional closure, shared habitat, host state and indirect association.
3. Choose a dependence-aware association or dynamical model with explicit identifiability assumptions.
4. Challenge inferred edges under sampling, processing, covariate and time-lag changes.
5. Derive a prospective environmental or nonhazardous model-system comparison that distinguishes interaction from shared cause.

## Checks and failure handling

- A co-occurrence network is not a validated interaction network or evidence of causation.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An interaction hypothesis map and discriminating validation design. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
