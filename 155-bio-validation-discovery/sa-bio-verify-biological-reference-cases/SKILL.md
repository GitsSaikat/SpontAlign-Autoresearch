---
name: sa-bio-verify-biological-reference-cases
description: "Use when you need to check computational methods before interpreting biological results."
---

# Verify biological reference cases

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Identify the exact computational claim and a tiny analytic, synthetic or trusted reference case.
2. Freeze inputs, expected invariants, tolerance and the provenance of the reference.
3. Execute the supported check with actual commands, versions and raw outputs recorded.
4. Investigate disagreement through representation, API, numerical and assumption differences within finite retry caps.
5. Report what was verified and which biological-validity obligations remain separate.

## Checks and failure handling

- Passing a synthetic or software reference check cannot certify assay accuracy or a biological mechanism.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A reference-case execution record and evidence-level handoff. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
