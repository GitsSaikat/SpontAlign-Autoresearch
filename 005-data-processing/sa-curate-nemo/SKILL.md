---
name: sa-curate-nemo
description: "Use when you need to build or debug a scalable NeMo Curator data-cleaning pipeline."
---

# Curate datasets with NeMo Curator

## Inputs and scope

Raw corpus manifest, schema, languages/modalities, retention policy, deduplication unit, and compute backend. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Inspect the installed Curator API and run each proposed stage on a small, representative sample.
2. Define quality rules and duplicate criteria with reason codes; retain immutable source IDs and original data separately.
3. Detect duplicate clusters across prospective splits before fitting downstream models; separate privacy review from quality scoring.
4. Execute staged transforms with row counts, rejected-sample examples, resource logs, and restartable outputs.

## Checks and failure handling

- Audit false removals across languages and groups instead of treating heuristic scores as ground truth.
- Verify output schemas, duplicate isolation, and privacy handling; never claim automatic redaction guarantees anonymity.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Versioned curation recipe, retained/rejected manifests, stage-level counts, and sampled quality audit. Record the checks executed and their evidence.

## Resources

- [references/deduplication.md](references/deduplication.md)
- [references/filtering.md](references/filtering.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
