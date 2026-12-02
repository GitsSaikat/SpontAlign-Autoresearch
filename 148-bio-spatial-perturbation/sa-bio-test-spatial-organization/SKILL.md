---
name: sa-bio-test-spatial-organization
description: "Use when you need to evaluate tissue organization with appropriate spatial null models."
---

# Test spatial biological organization

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the spatial feature, independent specimen, neighborhood scale and target biological relationship.
2. Construct a graph respecting physical distance, tissue boundaries, sampling density and compartment structure.
3. Choose a null/resampling scheme preserving relevant spatial dependence and sample design.
4. Test prespecified associations across specimens and scales with appropriate multiplicity handling.
5. Challenge associations under registration, segmentation, density and annotation uncertainty.

## Checks and failure handling

- Spatial proximity does not establish cell-cell communication, and permuting all cells across specimens can create an invalid null.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A specimen-aware spatial association report with null-model justification. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
