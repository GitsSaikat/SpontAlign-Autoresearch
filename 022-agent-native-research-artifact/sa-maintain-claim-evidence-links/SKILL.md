---
name: sa-maintain-claim-evidence-links
description: "Use when you need to maintain explicit support and contradiction records for research claims."
---

# Maintain claim-evidence links

## Inputs and scope

Claims, studies/analyses, evidence files, source locators, and existing IDs. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Give each claim a precise scope, status, assumptions, and falsification or challenge criteria.
2. Link supporting, contradicting, and contextual evidence with exact locations.
3. Distinguish direct evidence from interpretation and identify dependencies on other claims.
4. Reassess status when evidence changes, preserving the prior version and reason.

## Checks and failure handling

- A citation link alone does not establish support.
- Do not mark a claim supported when its primary evidence is missing or invalid.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Versioned claim/evidence records and unsupported or conflicting-claim report. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
