---
name: sa-bio-construct-metabolic-models
description: "Use when you need to define biological assumptions and constraints for metabolic analysis."
---

# Construct metabolic model contracts

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define organism/strain, environment, compartments, reaction identifiers and intended biological question.
2. Inspect stoichiometry, charge/mass balance, exchanges, units, maintenance and biomass assumptions.
3. Reconcile supplied constraints and reference phenotypes before selecting a computational objective.
4. Test no-substrate, known feasible and infeasible cases with explicit solver status.
5. Freeze model/constraint identities and distinguish reconstruction, gap filling and independently supported biology.

## Checks and failure handling

- A feasible reconstruction does not establish that every included reaction operates or that the chosen objective reflects cell behavior.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A metabolic model/constraint contract and feasibility checks. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
