---
name: sa-audit-model-artifact-trust
description: "Use when you need to review and round-trip scikit-learn artifacts with skops."
---

# Audit model artifact trust

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the artifact producer, provenance, expected estimator types, dependency versions and permitted loading environment before opening a model.
2. Inspect the file structure and get_untrusted_types output through the retained skops interface without automatically trusting all reported types.
3. Review each proposed type against the expected model and producer. Record an explicit, minimal trust decision; isolate inspection from valuable credentials and data.
4. Load an approved artifact in the declared environment and compare predictions, preprocessing, shapes and numerical tolerances against fixed producer-side fixtures.
5. Test a rejected type and a changed artifact identity. Bind export, approval and round-trip results to the exact file hash and environment.

## Checks and failure handling

- A skops file is not a safety certificate. Never turn get_untrusted_types directly into an automatic allowlist; a trusted type can still produce a scientifically incorrect model.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

An artifact identity, explicit type review, trust decision and verified predictive round-trip. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
