---
name: sa-econ-evaluate-randomized-programs
description: "Use when you need to analyze economic experiments with assignment-consistent inference."
---

# Evaluate randomized economic programs

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover assignment probabilities, blocks, clusters, baseline outcomes and intended estimand before outcome analysis.
2. Estimate intention-to-treat under the actual assignment scheme and prespecified covariate adjustment.
3. Check attrition, missing outcomes, compliance, spillovers and implementation differences by arm.
4. Use design-consistent uncertainty and multiplicity handling; distinguish treatment assignment from treatment received.
5. Report cost, heterogeneous outcomes and take-up alongside effect estimates; mark any post-hoc analyses exploratory.

## Checks and failure handling

- Random assignment does not eliminate differential attrition or interference. Per-protocol comparisons may lose randomization.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An assignment-to-outcome audit and program evaluation with distributional and cost evidence. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
