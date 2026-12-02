---
name: sa-verify-retrieved-evidence
description: "Use when you need to check whether retrieved passages support a proposed claim."
---

# Verify retrieved evidence

## Inputs and scope

Claim, retrieved passages, original source locations, and evidence quality criteria. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Resolve each passage to its source and surrounding context.
2. Classify direct support, contradiction, background, or insufficient evidence.
3. Check conditions, population, quantities, and quotation fidelity.
4. Produce a scoped statement with source links and unresolved contradictions.

## Checks and failure handling

- Similarity rank is not evidence strength.
- Do not infer absence of evidence from a single unsuccessful query.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Claim-passage assessment table and an evidence-grounded statement. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
