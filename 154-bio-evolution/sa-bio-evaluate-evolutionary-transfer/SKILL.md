---
name: sa-bio-evaluate-evolutionary-transfer
description: "Use when you need to test how biological conclusions transfer across species and populations."
---

# Evaluate evolutionary transfer

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define source and target organisms/populations, phenotype and intended scope of transfer.
2. Audit orthology, assay comparability, environment, ancestry and selected sampling.
3. Separate conserved sequence or pathway annotation from conserved quantitative function.
4. Test predictions on held-out lineages or populations with appropriate dependence and uncertainty.
5. Report boundary conditions and propose target-context evidence for unsupported extrapolations.

## Checks and failure handling

- Shared genes do not guarantee identical regulation, effect size or organismal phenotype.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A cross-context transfer assessment and validation priorities. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
