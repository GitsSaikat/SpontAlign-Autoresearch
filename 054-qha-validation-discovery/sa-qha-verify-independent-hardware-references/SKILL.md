---
name: sa-qha-verify-independent-hardware-references
description: "Use when you need to cross-check device calculations with analytic limits and independent tiny models."
---

# Verify independent hardware references

## Inputs and scope

Implementation/model, intended observable, convention and independent reference. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose an independently expressed reference rather than copying the same implementation path.
2. Check an appropriate LC/transmon, cavity/waveguide, infinite-well, decay or unitary-coupler limit.
3. Include a deliberately invalid unit/boundary/truncation case to test rejection and diagnosis.
4. Compare final observables and intermediate normalization/conservation across a controlled refinement ladder.
5. Resolve discrepancies before downstream claims and report exactly which physics, numerical methods and APIs were exercised.

## Checks and failure handling

- Passing a tiny reference does not validate an arbitrary full-chip design.
- Agreement between two tools with the same omitted physics is limited evidence.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Known-answer fixtures, actual outputs, discrepancy diagnosis and bounded validation coverage. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
