---
name: sa-cc-audit-proof-trust
description: "Use when you need to check whether a machine-checked result supports the scientific claim being made."
---

# Audit proof trust and semantic adequacy

## Inputs and scope

Theorem artifacts, build logs, dependencies, model contract and public claim. Read [the complexity scientific contract](references/cc-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover existing decisions; infer routine defaults and ask only for indispensable missing intent, access or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Rebuild in a pinned clean environment and record compiler, library and theorem hashes.
2. Inspect placeholders, assumptions, axioms, oracle use and generated-code trust boundaries with ecosystem-appropriate tools.
3. Compare the exact theorem to the prose claim, including input domain, quantifiers, resource and asymptotic limit.
4. Check cost-adequacy, encoding and reduction lemmas that connect the formal model to the intended algorithm.
5. Classify the result as checked under listed assumptions, partially formalized, analyzer-reported, tested or unexecuted, with each gap visible.

## Checks and failure handling

- Kernel checking does not validate an incorrectly specified problem.
- A generated analyzer proof explanation is not automatically an independently checked certificate.
- Preserve failed proofs, rejected conjectures, counterexamples and unknown outcomes. Diagnose within the recorded retry budget; do not silently weaken the statement.

## Deliverable

A trust and semantic-adequacy report linked to the exact built artifacts. Separate checked proofs, mathematical arguments, analyzer reports, empirical observations and proposed work. Record the assumptions and next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
