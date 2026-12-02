---
name: sa-qkd-design-causal-ablations
description: "Use when you need to test why a QKD method changes rates, noise, or network behavior."
---

# Design causal QKD ablations

## Inputs and scope

Candidate improvement, baseline, competing mechanisms, and available interventions. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. List explanatory alternatives such as better calibration, reduced leakage, relaxed trust, or extra resource supply.
2. Choose one-variable interventions that discriminate them and specify expected outcomes.
3. Match security definition, finite block, tuning effort, data access, and resource budget.
4. Use paired/blocked designs when valid, retain all aborts, and analyze rates with the actual unit.
5. Confirm the explanation on fresh conditions and report mechanisms still observationally indistinguishable.

## Checks and failure handling

- An improved score does not identify its cause.
- Removing a security penalty is not an engineering improvement unless the theorem permits it.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Mechanistic ablation protocol, observed contrasts, counterevidence, and remaining explanations. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
