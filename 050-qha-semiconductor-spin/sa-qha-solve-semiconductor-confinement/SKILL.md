---
name: sa-qha-solve-semiconductor-confinement
description: "Use when you need to model electrostatics and quantum confinement with validated device assumptions."
---

# Solve semiconductor confinement

## Inputs and scope

Geometry/heterostructure, materials, gates/contacts, temperature, charge model, and QTCAD access. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify electrostatic boundary conditions, band offsets, effective masses, work functions, doping and charge/occupation model.
2. Check units, material interfaces, neutrality/gauge conventions and simple Poisson/infinite-well limits.
3. Set up supported QTCAD Poisson/Schrodinger or self-consistent calculations and retain residuals/configuration when executed.
4. Converge mesh/domain, bound-state count and self-consistency without equating a small nonlinear residual to physical accuracy.
5. Compare predicted confinement and gate response with independent conditions and state model/parameter uncertainty.

## Checks and failure handling

- Cryogenic ionization and boundary assumptions can dominate the result.
- No QTCAD execution is implied when the licensed environment is absent.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Device/equation model, limiting/convergence checks, actual execution status, and confinement predictions. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
