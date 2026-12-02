---
name: sa-bio-estimate-cell-population-effects
description: "Use when you need to compare cellular abundance and expression across biological conditions."
---

# Estimate cell-population effects

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define whether the target is cell proportion, absolute abundance or within-state expression.
2. Use donor/sample-level replication, justified aggregation or hierarchical models and appropriate exposure denominators.
3. Audit capture efficiency, QC, annotation uncertainty, composition and condition-dependent missing populations.
4. Estimate prespecified contrasts with dependence-aware uncertainty and multiplicity handling.
5. Report population shifts separately from cell-intrinsic expression and validate with an orthogonal measurement where feasible.

## Checks and failure handling

- More captured cells do not necessarily mean more cells in the tissue. Cell-level testing cannot replace condition replication across donors.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A donor-aware abundance/expression comparison and measurement caveats. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
