---
name: sa-compile-numerical-python
description: "Use when you need to evaluate Numba compilation and CPU parallelism for a numerical method."
---

# Compile numerical Python

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Specify the numerical algorithm, reference implementation, admissible inputs and floating-point requirements.
2. Compile a small typed CPU operation using the retained JIT or ufunc definition; inspect specialization and compilation behavior.
3. Check shape/type variants, exceptional inputs and equivalence to the reference before enabling parallel execution or fastmath.
4. Compare serial compiled and parallel variants with controlled thread counts, warm-up and compilation recorded separately.
5. Validate the chosen variant on representative held-out inputs; explain whether gains come from compilation, vectorization or parallelism and retain the error budget.

## Checks and failure handling

- Check loop dependencies and races before using prange. Fastmath changes arithmetic assumptions and needs observable-specific validation.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

A compiled numerical method, numerical checks and controlled CPU timing study. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
