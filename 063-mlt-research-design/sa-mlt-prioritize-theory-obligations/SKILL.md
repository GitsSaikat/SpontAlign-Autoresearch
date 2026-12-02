---
name: sa-mlt-prioritize-theory-obligations
description: "Use when you need to choose the next lemma, model, or counterexample search that most reduces uncertainty."
---

# Prioritize informative theory obligations

## Inputs and scope

Conjecture graph, proof failures, competing explanations and available budget. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Split the result into mathematical validity, semantic adequacy, computation and novelty obligations.
2. Mark each as checked, argued, assumed, tested, contradicted or missing.
3. Identify the smallest obligation that separates plausible explanations.
4. Compare costs of a hand derivation, lemma retrieval, adversarial example or bounded proof search.
5. Execute one informative attempt and update the graph, retaining inconclusive outcomes and stop decisions.

## Checks and failure handling

- A difficult tactic goal can reflect a false statement rather than weak automation.
- Prefer an informative model change over an unexplained larger search budget.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A ranked obligation queue and rationale for the next scientific action. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
