# Documented task scope

Translate the scientific objective into decisions, units, feasibility constraints and an explicit utility. Separate measured quantities from assumed costs and value judgments. Encode documented CP-SAT integer and Boolean variables, reified relations and resource bounds. State scaling and rounding errors when converting real quantities to integers. Check a hand-solvable instance and independently recompute every constraint and objective from the returned assignment before increasing model size. Set a bounded solve budget and record status, incumbent objective and best bound. Diagnose infeasibility by reducing to a small conflicting constraint set. Compare a simple feasible baseline and perturb uncertain inputs. Distinguish solver optimality for the encoded model from scientific adequacy and distributional consequences of the plan.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `ortools:13`: ortools/sat/docs/solver.md (definition).
- `ortools:16`: examples/python/memory_layout_and_infeasibility_sat.py (definition).
- `ortools:21`: ortools/sat/docs/boolean_logic.md (definition).
- `ortools:22`: ortools/sat/docs/integer_arithmetic.md (definition).
- `ortools:23`: ortools/sat/docs/channeling.md (definition).
- `ortools:24`: ortools/sat/docs/model.md (definition).
- `ortools:25`: ortools/sat/docs/troubleshooting.md (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
