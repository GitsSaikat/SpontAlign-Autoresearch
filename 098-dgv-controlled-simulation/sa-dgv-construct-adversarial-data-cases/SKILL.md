---
name: sa-dgv-construct-adversarial-data-cases
description: "Use when you need to find small datasets that distinguish competing verification or analysis claims."
---

# Construct discriminating data counterexamples

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. State the proposed invariant or claimed equivalence precisely.
2. Construct valid inputs that stress boundaries, dependence, rare categories and ambiguous text.
3. Search within a declared finite budget, preserving the input domain and task semantics.
4. Minimize a failing example while retaining its failure and verify it independently.
5. Use the counterexample to revise the contract or design a prospective discriminating test.

## Checks and failure handling

- A counterexample refutes the exact universal claim it violates; preserve its assumptions and reproducible failure.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A minimized counterexample, independent explanation and revised testable claim. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
