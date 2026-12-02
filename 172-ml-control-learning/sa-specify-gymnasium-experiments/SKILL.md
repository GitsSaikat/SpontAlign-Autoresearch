---
name: sa-specify-gymnasium-experiments
description: "Use when you need to define and verify an RL environment contract with Gymnasium."
---

# Specify Gymnasium experiments

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/ml-gpu-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the control question, state/observation distinction, action space, reward, horizon and intervention.
2. Inspect retained Env/space/vector definitions and record reset, step, seed, wrapper and autoreset conventions.
3. Run tiny known-transition fixtures and check reward, terminal/truncated flags, final observations and observation/action validity.
4. Check independent random streams and wrapper order; count environment transitions separately from vector steps and rendered frames.
5. Freeze the environment protocol before policy comparison; preserve independent evaluation seeds and report what the environment can test.

## Checks and failure handling

- Termination and time-limit truncation have different value-bootstrap consequences. Preserve final observations across autoreset and keep simulator seeds separate from independent real-world evidence.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, predictive performance and independent scientific confirmation.

## Deliverable

An executable environment contract, transition fixtures and frozen evaluation protocol. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Task source reading guide](references/source-notes.md)
- [Study record](templates/study-record.json)
