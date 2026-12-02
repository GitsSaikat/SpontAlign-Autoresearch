---
name: sa-extract-instructor
description: "Use when you need to build typed extraction using Instructor and explicit validation."
---

# Extract structured data with Instructor

## Inputs and scope

Source records, target schema, provider/model, nullability policy, and retry budget. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Design a typed schema that distinguishes missing, uncertain, and inapplicable values.
2. Include source spans or identifiers for extracted factual fields where practical.
3. Configure bounded retries and domain validators, separating transport failures from invalid content.
4. Evaluate on annotated cases including absent evidence, conflicting values, and malformed source records.

## Checks and failure handling

- Do not fill missing evidence merely to satisfy a required schema field.
- Check factual extraction accuracy separately from successful Pydantic/schema validation and report retry/cost distributions.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Extraction schema/client configuration, annotated regression set, and field-level accuracy/failure report. Record the checks executed and their evidence.

## Resources

- [references/examples.md](references/examples.md)
- [references/providers.md](references/providers.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/validation.md](references/validation.md)
