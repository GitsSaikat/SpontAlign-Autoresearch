---
name: sa-bio-design-omics-contrasts
description: "Use when you need to translate biological comparisons into identifiable statistical contrasts."
---

# Design interpretable omics contrasts

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Map treatment, genotype, tissue, time, pairing and batches to the intended biological comparison.
2. Write design and contrast equations with explicit reference levels and interaction meaning.
3. Check rank, support and whether requested comparisons are observed or extrapolated.
4. Validate coefficient/contrast interpretation with a tiny synthetic design before fitting real data.
5. Report the estimand and unsupported contrasts rather than adjusting until a favorable gene list appears.

## Checks and failure handling

- An interaction effect differs from a main effect, and comparing separate significance calls is not a test of a difference.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A design/contrast map and estimability checks. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
