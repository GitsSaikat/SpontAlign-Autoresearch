---
name: sa-detect-prompt-injection
description: "Use when you need to evaluate or integrate Prompt Guard detection at untrusted-content boundaries."
---

# Detect prompt injection

## Inputs and scope

Classifier revision, label mapping, input sources, context limit, and benign/adversarial test corpus. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Separate user instructions from retrieved documents, tool output, and quoted text before classification.
2. Inspect classifier labels and truncation behavior; chunk long documents with overlap and retain source offsets.
3. Calibrate on benign research/security discussion as well as attacks, keeping a final untouched test set.
4. Combine classifier signals with tool permissions and instruction/data separation; record the chosen handling of flagged content.

5. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Freeze injection and benign-control cases, target access and query budget. Use the retained garak probe/detector implementations, adjudicate detector errors, and report attack success together with useful benign task completion.

## Checks and failure handling

- Test attacks at chunk boundaries, multilingual inputs, and quoted attack descriptions.
- Report false positives and missed attacks; a negative classifier score must not elevate untrusted text into authority.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Boundary map, classifier/chunking configuration, calibration report, and adversarial regression cases. Record the checks executed and their evidence.

## Resources

- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
