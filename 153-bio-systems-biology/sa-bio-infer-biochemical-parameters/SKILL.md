---
name: sa-bio-infer-biochemical-parameters
description: "Use when you need to estimate identifiable biochemical parameters from imperfect observations."
---

# Infer biochemical parameters

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define measured species, time scales, initial conditions and a generative observation model.
2. Inspect structural/practical identifiability and sensitivity before parameter estimation.
3. Fit justified parameter combinations with units, bounds or priors and realistic noise/dependence.
4. Use profiles, predictive checks and alternate initializations to diagnose ridges and model mismatch.
5. Report identifiable combinations and design an additional readout where rivals diverge.

## Checks and failure handling

- A precise optimizer covariance or narrow conditional posterior can hide nonidentification and unmodeled calibration error.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A parameter-identifiability report and next informative measurement. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
