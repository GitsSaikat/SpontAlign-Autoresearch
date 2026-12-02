---
name: sa-verify-constrained-research-plans
description: "Use when you need to formulate and verify constrained experiment or resource plans with OR-Tools CP-SAT."
---

# Verify constrained research plans

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Translate the scientific objective into decisions, units, feasibility constraints and an explicit utility. Separate measured quantities from assumed costs and value judgments.
2. Encode documented CP-SAT integer and Boolean variables, reified relations and resource bounds. State scaling and rounding errors when converting real quantities to integers.
3. Check a hand-solvable instance and independently recompute every constraint and objective from the returned assignment before increasing model size.
4. Set a bounded solve budget and record status, incumbent objective and best bound. Diagnose infeasibility by reducing to a small conflicting constraint set.
5. Compare a simple feasible baseline and perturb uncertain inputs. Distinguish solver optimality for the encoded model from scientific adequacy and distributional consequences of the plan.

## Checks and failure handling

- FEASIBLE is not OPTIMAL; UNKNOWN is not INFEASIBLE. Never execute an allocation merely because a solver returned it. Verify practical feasibility and record who benefits or loses under alternative objectives.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A documented model, independent assignment checker, solve evidence and sensitivity-informed research plan. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
