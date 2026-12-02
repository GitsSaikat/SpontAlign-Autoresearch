---
name: sa-verify-research-citations
description: "Use when you need to verify bibliography metadata and whether citations support their attached claims."
---

# Verify research citations

## Inputs and scope

Manuscript citations, bibliography, source files/links, and verification scope. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Resolve each work through authoritative publisher, repository, or bibliographic records.
2. Match title, authors, year, venue, identifier, and publication version.
3. Read the relevant passage and classify support for the manuscript statement.
4. Correct metadata and mark unresolved or unsupported citations visibly.

## Checks and failure handling

- Never invent a DOI or substitute a similarly titled work silently.
- Retracted/corrected works require explicit context; verification is not merely URL resolution.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Verified bibliography, claim-source audit, and unresolved-reference list. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
