---
name: sa-bio-challenge-cellular-trajectories
description: "Use when you need to evaluate inferred biological progressions without confusing them with measured time."
---

# Challenge cellular trajectories

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the proposed progression, sampling times and competing branching or mixture explanations.
2. Inspect how representation, graph construction, root choice and missing states determine the inferred ordering.
3. Compare ordering with independently measured time, lineage, perturbation or molecular markers.
4. Test stability across donors and plausible processing without choosing the most favorable trajectory.
5. Derive a prospective temporal or lineage prediction and mark unsupported direction or fate claims.

## Checks and failure handling

- Pseudotime is an inferred ordering, not elapsed time, lineage tracing or proof of a developmental mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A trajectory hypothesis with stability, external evidence and discriminating follow-up. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
