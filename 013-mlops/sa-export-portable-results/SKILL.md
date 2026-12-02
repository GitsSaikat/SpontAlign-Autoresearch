---
name: sa-export-portable-results
description: "Use when you need to package run results independently of a tracking vendor."
---

# Export portable results

## Inputs and scope

Run records, metric schemas, raw/derived outputs, artifact locations, and sharing scope. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Export raw metrics with units, steps, timestamps, and source run IDs.
2. Include resolved configuration, dependency identities, and artifact checksums.
3. Document missing/private/externally hosted items explicitly.
4. Reload the package and regenerate one representative table or figure.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). For scikit-learn exports, inspect skops artifact types and record an explicit minimal trust decision before loading. Verify prediction and preprocessing round-trips against frozen fixtures and bind evidence to file hashes and dependency versions.

## Checks and failure handling

- Check exported counts and values against source logs.
- Do not bundle credentials or unlicensed data.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Portable results bundle, schema, manifest, and regeneration evidence. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
