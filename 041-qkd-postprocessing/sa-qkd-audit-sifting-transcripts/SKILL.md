---
name: sa-qkd-audit-sifting-transcripts
description: "Use when you need to verify raw-key selection and public information flow through QKD postprocessing."
---

# Audit sifting and QKD transcripts

## Inputs and scope

Protocol transcript/schema, synthetic or authorized records, basis/intensity labels, and key map. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Trace every emitted, detected, sifted, sampled, disclosed, discarded, and retained event with consistent IDs.
2. Check basis/key-map conventions, alignment, duplicates, time windows, and deterministic replay on a tiny synthetic trace.
3. Remove publicly revealed estimation bits from candidate raw key and inventory all key-dependent announcements.
4. Keep labels used for evaluation unavailable to decoder/protocol inference unless the model grants them.
5. Save public/synthetic audit records without retaining real raw/final keys or secret random seeds in shared artifacts.

## Checks and failure handling

- A shared PRNG seed can create artificial agreement and is not an authenticated QKD exchange.
- Transcript length alone may not equal leakage without the selected proof argument.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

Stage count conservation, information-flow audit, alignment checks, and leakage obligations. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
