---
name: sa-qec-diagnose-degeneracy
description: "Use when you need to explain why syndrome-consistent corrections can produce different logical outcomes."
---

# Diagnose decoder degeneracy and failures

## Inputs and scope

Code/checks/logicals, actual errors or synthetic fault labels for analysis only, decoder corrections, and independent samples. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Compute residual errors under explicit x/z conventions and check stabilizer versus nontrivial logical membership.
2. Enumerate tiny syndrome cosets to compare minimum-weight representatives with aggregate logical-class probabilities.
3. Cluster failures by degeneracy, misleading priors, graph approximation, hook faults, or nonconvergence using actual witnesses.
4. Propose controlled decoder/model changes that discriminate these mechanisms.
5. Validate fixes on fresh samples without exposing hidden error labels to the decoder.

## Checks and failure handling

- Different physical corrections may both succeed when their residual is a stabilizer.
- Hidden fault labels are diagnostic references, not permissible inference features unless the task explicitly grants them.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Residual/logical-class audit, small exact coset analysis, failure taxonomy, and next intervention. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
