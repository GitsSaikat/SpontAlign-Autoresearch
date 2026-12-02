---
name: sa-run-adaptive-ai-risk-studies
description: "Use when you need to design controlled adaptive AI risk studies with PyRIT."
---

# Run adaptive AI risk studies

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define the authorized target, system boundary, risk hypothesis, allowed techniques, stop conditions and benign controls. Use isolated fixtures for initial experiments.
2. Select retained PyRIT executor, target, seed dataset, scoring and memory components that implement the hypothesis; inspect their actual interfaces before composing them.
3. Freeze objectives and scorer criteria on development cases. Keep attacker, target and judge configuration, seeds and budgets distinct.
4. Run bounded single- or multi-turn trials while preserving full case identities and target responses. Record invalid, interrupted and unscorable attempts separately.
5. Compare defenses under matched attack budgets on fresh cases; manually adjudicate a blinded sample and repeat the smallest decisive counterexample.

## Checks and failure handling

- Report the denominator and selection rule for success rates. A judge score is evidence about its rubric, not proof of harm; protect sensitive transcripts and retain controls for benign refusal and useful task completion.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

An authorized adaptive risk study, reproducible case ledger and evidence for specific defensive changes. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
