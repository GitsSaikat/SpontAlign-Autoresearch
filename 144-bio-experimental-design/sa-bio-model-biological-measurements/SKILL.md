---
name: sa-bio-model-biological-measurements
description: "Use when you need to link latent biological quantities to imperfect assay observations."
---

# Model biological measurements

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the biological quantity and the chain from sampling through preparation, assay and recorded value.
2. Model calibration, detection/censoring, saturation, compositional sampling, background and missingness.
3. Choose likelihood, units and transformations appropriate to the assay rather than to plotting convenience.
4. Check synthetic recovery, controls and predictive residuals across conditions, batches and intensity ranges.
5. Propagate measurement uncertainty separately from biological variation and model discrepancy.

## Checks and failure handling

- An observed zero may be absence, dropout or below detection. Imputation cannot establish an unmeasured biological quantity.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A generative measurement model and assay-validity checks. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
