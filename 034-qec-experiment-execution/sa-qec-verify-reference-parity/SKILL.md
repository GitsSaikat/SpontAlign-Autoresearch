---
name: sa-qec-verify-reference-parity
description: "Use when you need to cross-check matrices, circuits, detector models, and decoder outputs against independent tiny references."
---

# Verify QEC representation and reference parity

## Inputs and scope

Two representations/backends, explicit conventions, tiny codes/faults, and numerical/statistical tolerance. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define equivalent checks, logicals, fault distributions, and record/bit ordering before comparing outputs.
2. Test asymmetric injected errors and known nontrivial logicals, not only zero syndrome or symmetric examples.
3. Compare exact algebra/enumerated probabilities with sampled circuit or decoder results.
4. Check single versus batched and packed versus unpacked paths preserve the same observable predictions.
5. Recheck after any conversion, compiler, decoder, or dependency update and isolate the first disagreement.

## Checks and failure handling

- Matching marginal detector frequencies need not establish the same detector-logical joint distribution.
- Use an independent reference mechanism rather than calling the same implementation twice.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Convention maps, parity cases, exact/statistical checks, and discrepancy diagnosis. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
