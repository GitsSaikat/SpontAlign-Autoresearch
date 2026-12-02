---
name: sa-qml-audit-theory-assumptions
description: "Use when you need to check whether a theoretical QML claim applies to a concrete algorithm and experiment."
---

# Audit QML theoretical assumptions

## Inputs and scope

Claim or theorem source, access/encoding model, circuit family, noise assumptions, and intended conclusion. Read [the QML scientific contract](references/qml-scientific-contract.md) and [the shared research contract](references/research-contract.md). Recover established project choices; infer ordinary defaults within the contract. Ask only for indispensable missing scientific intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Read the actual theorem or derivation and list its quantifiers, distribution, precision, success probability, and asymptotic regime.
2. Map assumptions to the implementation: data loading, oracle access, measurements, connectivity, and training resources.
3. Separate representational expressivity, learnability, sample complexity, and computational efficiency.
4. Construct small counterexamples or exact numerical checks where possible without presenting them as proofs.
5. Report which assumptions hold, fail, or remain unverified, and reformulate the claim at the supported scope.

## Checks and failure handling

- Do not translate an oracle-model speedup into an end-to-end application speedup without loading/readout costs.
- Verify each theoretical claim against its stated theorem, assumptions and proof; label new arguments as derivations.
- If a check fails, preserve diagnostics, test the smallest suspected cause, and retry only within the declared budget. Keep invalid outputs out of claim support; record a precise blocker if unresolved.

## Deliverable

Assumption-to-implementation matrix, checked counterexamples, and a justified claim scope. Distinguish executed measurements, exploratory interpretations, and proposed next work.

## Resources

- [Source reading guide](references/source-notes.md)
- [Task-relevant source excerpts](references/source-excerpts.json)
- [Protocol and execution record](templates/study-record.json)
