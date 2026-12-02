---
name: sa-qec-audit-source-environment
description: "Use when you need to resolve QEC API/version conflicts and prepare reproducible local execution."
---

# Audit QEC sources and environments

## Inputs and scope

Stim, PyMatching, Sinter, and LDPC TXT sources; installed releases; intended capabilities/platform. Read [the QEC scientific contract](references/qec-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing choices and infer ordinary defaults; ask only for indispensable scientific intent, access, or consequential authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Read collection headers and source locators. Distinguish commit-pinned development references from stable-release documentation.
2. Inventory Python, package versions, platform, multiprocessing start method, and compiled dependencies before installing or changing anything.
3. Verify required signatures and supported graph/error/circuit formats against the installed release and matching official sources.
4. Run tiny algebra and API tests in an isolated environment and record the exact dependency freeze.
5. Record the exact documented operation, compatible version, tested configuration and scientific acceptance criterion.

## Checks and failure handling

- Stim and Sinter snapshots may expose unreleased APIs; the PyMatching/LDPC collections do not guarantee latest coverage.
- Keep benchmark timing claims from documentation separate from locally measured performance.
- Preserve failed invariants and counterexamples. Diagnose the smallest suspect case within the retry budget; do not use invalid or missing outputs to support a claim.

## Deliverable

Source/version compatibility matrix, isolated environment, smoke outcomes, and capability gaps. Separate actual measurements/proofs, exploratory interpretation, and proposed work. State remaining uncertainty and the next scientific decision.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-local source excerpts](references/source-excerpts.json)
- [Scientific study record](templates/study-record.json)
