---
name: sa-qkd-verify-independent-references
description: "Use when you need to cross-check QKD conventions and calculations using exact tiny references."
---

# Verify QKD implementations independently

## Inputs and scope

Implementation, synthetic fixture, reference formula, conventions, and expected invariants. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose an independently expressed reference rather than copying the same implementation twice.
2. Check basis/key-map alignment, count conservation, entropy limits, confidence tails, and hashing dimensions as relevant.
3. Include an ideal limit, a deliberately invalid case, and a model-specific known nonzero effect such as intercept-resend QBER.
4. Compare results at declared tolerances and trace discrepancies to the smallest counterexample.
5. Preserve failures and stop downstream claims until corrected; document which mathematics and APIs were actually exercised.

## Checks and failure handling

- A BB84 toy with expected 25% intercept-resend QBER does not test all attacks or prove secrecy.
- A shared bug can survive comparisons that reuse the same code/data transform.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Independent fixtures, actual outputs, discrepancy diagnosis, and precise validation coverage. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
