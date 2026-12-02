---
name: sa-mlt-reconstruct-optimization-certificates
description: "Use when you need to turn numerical dual evidence into a checkable exact optimization argument when possible."
---

# Reconstruct optimization proof certificates

## Inputs and scope

PEP/SDP formulation, dual multipliers, residual matrices and target inequality. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Recover the exact weighted inequalities represented by the numerical dual solution.
2. Propose rational or symbolic coefficients and state sign/PSD obligations.
3. Verify constraint matching and the final identity using exact arithmetic or certified enclosures.
4. Check PSD by a justified exact factorization or another suitable certificate, not by floating eigenvalues alone.
5. Assemble a symbolic proof and, where feasible, reconstruct it in Lean; distinguish finite-horizon certification from a general iteration theorem.

## Checks and failure handling

- Rationalizing multipliers can destroy feasibility or worsen the bound.
- The local certificate checker supports only its documented sufficient certificate forms and does not certify arbitrary SDP solves.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

An exact certificate or a clearly scoped numerical candidate with failed obligations retained. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Exact rational PSD certificate checker](scripts/check_psd_certificate.py): from this skill folder run `python scripts/check_psd_certificate.py templates/psd-certificate.json`. It verifies only a supplied sufficient weighted outer-product factorization with nonnegative weights; it does not search for one, prove an SDP bound, or check a Lean theorem. Rejection leaves PSD unresolved. Inputs use integer coefficients or exact rational strings; the helper accepts matrix dimensions up to 32 and at most 128 factor rows.
