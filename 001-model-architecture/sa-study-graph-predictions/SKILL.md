---
name: sa-study-graph-predictions
description: "Use when you need to evaluate graph neural predictions with PyTorch Geometric under explicit information boundaries."
---

# Study graph predictions

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define node, edge or graph prediction, the observation time and whether the scientific claim is transductive, inductive or temporal.
2. Create splits before fitting transforms. Separate supervision edges from message-passing edges and check reverse-edge, entity and future-information leakage.
3. Build the retained neighbor or link loader with explicit fanouts, seed nodes, labels and edge types. Verify a tiny graph by hand against sampled neighborhoods and index mappings.
4. Compare a graph model with feature-only and simple structural baselines under matched budgets. Audit negative sampling and whether sampled negatives can be true unobserved links.
5. Freeze the model and sampling protocol before independent evaluation; ablate structure, features and time information to identify which mechanism explains gains.

## Checks and failure handling

- RandomLinkSplit alone does not establish temporal validity or entity independence. Sampling randomness and shared neighbors induce dependence; compute uncertainty at the relevant independent unit.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A graph study with split identities, information-flow checks, baseline comparisons and mechanism tests. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
