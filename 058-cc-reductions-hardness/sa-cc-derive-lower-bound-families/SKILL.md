---
name: sa-cc-derive-lower-bound-families
description: "Use when you need to construct and validate lower-bound arguments for a precisely stated computation model."
---

# Derive model-specific lower bounds

## Inputs and scope

Problem, model, resource, algorithm class and proposed lower-bound technique. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose an adversary, counting, information, indistinguishability or another appropriate technique and select the argument supported by the bundled definitions.
2. State what operations and observations an algorithm is allowed and how resource use is measured.
3. Build a hard input family or distribution and prove validity and distinguishability requirements.
4. Derive the quantified lower bound and identify any restriction to deterministic, comparison, query or other algorithms.
5. Attempt to break the argument with preprocessing, randomization, alternative encodings and a model change.

## Checks and failure handling

- A comparison-model lower bound is not an unrestricted RAM lower bound.
- Worst-case evidence for one algorithm does not lower-bound every algorithm.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A lower-bound argument with explicit model restrictions, quantifiers and counterchallenge results. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
