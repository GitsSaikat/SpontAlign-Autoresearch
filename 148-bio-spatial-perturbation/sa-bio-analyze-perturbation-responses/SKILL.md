---
name: sa-bio-analyze-perturbation-responses
description: "Use when you need to estimate biological responses while preserving perturbation assignment and controls."
---

# Analyze biological perturbation responses

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define intervention, assignment unit, timing, control, exposure and causal or descriptive target.
2. Audit perturbation identity/efficacy, donor/batch balance, viability, selection and interference.
3. Estimate prespecified responses with biological-unit replication and appropriate covariates.
4. Compare target-specific predictions against stress, growth, off-target and compositional alternatives.
5. Validate key responses on fresh units or an orthogonal assay before assigning a mechanism.

## Checks and failure handling

- A large embedding distance may reflect toxicity, cell composition or batch rather than the intended biological pathway.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A control-aware perturbation report and mechanism-discriminating validation plan. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
