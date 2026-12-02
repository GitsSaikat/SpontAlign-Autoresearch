---
name: sa-mlt-model-linear-operators
description: "Use when you need to connect finite-dimensional calculations and operator statements without hidden geometry assumptions."
---

# Model matrices norms and operators

## Inputs and scope

Matrices/operators, spaces, basis, norm and proposed spectral or quadratic inequality. Read [the ML/AI theory scientific contract](references/mlt-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior decisions and infer routine defaults; ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Fix real or complex scalars, dimensions, inner products, adjoints and coordinate conventions.
2. Distinguish symmetry/Hermitian structure, positive semidefiniteness, invertibility and conditioning.
3. Translate matrix expressions into quadratic forms or operator norms with a proved equivalence.
4. Check dimension, rank-deficient and repeated-eigenvalue cases before diagonalization or inversion.
5. Bound any finite-dimensional approximation error before transferring conclusions to infinite-dimensional spaces.

## Checks and failure handling

- Eigenvalues of a nonsymmetric matrix do not alone determine its operator norm.
- Numerical positive eigenvalues do not establish an exact PSD certificate.
- Preserve rejected conjectures, failed proofs, counterexamples and inconclusive runs. Diagnose within budget and record statement or assumption changes explicitly.

## Deliverable

A typed operator model, equivalent inequalities and explicit approximation/trust boundary. Separate conjectures, mathematical arguments, symbolic/numerical results, exact certificates and kernel-checked statements. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
