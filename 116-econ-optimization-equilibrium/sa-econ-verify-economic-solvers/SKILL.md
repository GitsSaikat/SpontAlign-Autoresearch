---
name: sa-econ-verify-economic-solvers
description: "Use when you need to check optimization and equilibrium calculations before interpretation."
---

# Verify economic solver results

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Record solver, version, model type, scaling, starts, bounds and stopping tolerances.
2. Inspect termination status separately from solution availability; reject infeasible or unbounded results as optimal solutions.
3. Check primal feasibility, objective reconstruction and applicable dual/KKT or complementarity residuals.
4. For nonconvex models compare justified starts and report local solutions and gaps honestly; for MIP retain bounds and integrality gaps.
5. Perturb inputs, refine tolerances and compare a small independent calculation before using economic interpretations.

## Checks and failure handling

- A zero exit code is not proof of optimality. MIP duals and local nonlinear multipliers need care before shadow-price interpretation.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

A solver certificate record with verified scope and unresolved gaps. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
