---
name: sa-audit-tokenization
description: "Use when you need to measure tokenization quality across languages and input types."
---

# Audit tokenization coverage

## Inputs and scope

Frozen tokenizers, held-out corpus, language/group labels, and length constraints. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define normalization-aware reconstruction and vocabulary coverage expectations.
2. Measure fertility, unknown tokens, byte fallback, and truncation by source group.
3. Inspect offsets and special-token collisions on adversarial Unicode/empty cases.
4. Compare task-relevant consequences under matched input budgets.

## Checks and failure handling

- Keep tokenizer-fitting text separate from the audit.
- Do not compare raw token loss across incompatible vocabularies without a valid normalization.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Coverage/slice table, problematic examples, and recommended remediation. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Task record template](templates/task-record.json) — copy into the project; replace unknowns with established values.
