---
name: sa-bio-analyze-biomolecular-dynamics
description: "Use when you need to estimate molecular observables with appropriate sampling uncertainty."
---

# Analyze biomolecular dynamics

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define topology, atom selections, units, periodicity and biological observable before trajectory processing.
2. Validate coordinate unwrapping, alignment and atom identity on representative frames.
3. Compute prespecified observables with equilibration, correlation and independent-run structure documented.
4. Assess stability across sampling windows, starts and plausible analysis definitions.
5. Report uncertainty and unresolved slow transitions rather than treating frame count as independent sampling.

## Checks and failure handling

- Low RMSD or a long trajectory does not demonstrate equilibrium or convergence of the biological observable.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

An observable-level trajectory report with effective sampling and convergence evidence. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
