---
name: sa-test-predictive-model-security
description: "Use when you need to test predictive model robustness under explicit adversarial threat models with ART."
---

# Test predictive model security

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Specify adversary knowledge, query access, permitted perturbations, target behavior and evaluation population before choosing an ART attack.
2. Wrap the frozen estimator with correct input bounds, preprocessing and label conventions. Establish clean performance and an independent attack-success predicate.
3. Select the retained BoundaryAttack, HopSkipJump or SquareAttack implementation according to access and perturbation assumptions. Verify a tiny controlled case before a bounded sweep.
4. Compare attacked and benign controls at matched distortion and query budgets, counting attempted, successful, invalid and exhausted cases explicitly.
5. Evaluate candidate defenses on fresh data and attack seeds. Inspect preprocessing and gradient or query artifacts, then test a distinct retained attack where its threat model is comparable.

## Checks and failure handling

- Failed optimization is not a robustness certificate. Recompute perturbation validity and target predictions independently. Poisoning examples establish a separate training-time threat model and require a separate study.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A frozen threat model, clean and adversarial outcomes, validity checks and bounded defensive conclusions. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
