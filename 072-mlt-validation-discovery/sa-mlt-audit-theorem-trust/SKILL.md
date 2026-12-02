---
name: sa-mlt-audit-theorem-trust
description: "Use when you need to verify that a formal or computer-assisted result supports the intended ML scientific statement."
---

# Audit theorem trust and claim adequacy

## Inputs and scope

Claim, formal statements, proof artifacts, exact tool versions and source assumptions. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Rebuild the final theorem in its pinned environment and retain complete diagnostics.
2. Inspect placeholders, axioms, imported assumptions, oracles and external certificates with ecosystem-appropriate tooling.
3. Compare the formal theorem to the prose claim, including sampling, norms, quantifiers and constants.
4. Audit the semantic connection between mathematical objects and executable models or solver encodings.
5. Assign a precise evidence status and list remaining gaps without replacing them with a blanket verified label.

## Checks and failure handling

- A proof of a vacuous or misencoded theorem is not a valid research conclusion.
- Foreign-assistant proofs and SMT results are not automatically Lean-checked.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A theorem-specific trust report and the strongest justified scientific claim. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
