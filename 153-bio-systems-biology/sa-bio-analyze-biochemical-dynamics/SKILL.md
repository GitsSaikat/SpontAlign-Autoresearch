---
name: sa-bio-analyze-biochemical-dynamics
description: "Use when you need to study biological dynamical behavior with numerical and mechanistic checks."
---

# Analyze biochemical dynamics

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the dynamical regime, timescales, initial states and observable behavior of interest.
2. Choose deterministic or stochastic simulation consistent with molecular counts and assumptions.
3. Check numerical convergence, positivity, conservation and analytic or known reference limits.
4. Test stability, steady states, transients or variability across relevant parameters and initial conditions.
5. Derive a measurable prediction and distinguish model behavior from observed biological dynamics.

## Checks and failure handling

- A numerical oscillation or steady solver result may be a numerical artifact or an unstable/unreachable biological state.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A dynamical-regime analysis with verification and refuting predictions. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
