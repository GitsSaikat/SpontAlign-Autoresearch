---
name: sa-route-model-provider-workloads
description: "Use when you need to test model routing and provider fallback policies with LiteLLM."
---

# Route model provider workloads

## Inputs and scope

Recover the question, prior evidence, available code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the scientific contract](references/agent-security-scientific-contract.md), [execution contract](references/research-contract.md) and [documented scope](references/documented-scope.md). Define the scientific decision this work could change.

## Workflow

1. Define task strata, required model capabilities, data handling requirements and success, latency and total-cost endpoints before choosing a router.
2. Map allowed deployments to explicit provider and model identities. Read the retained router configuration and retry-policy implementation before selecting supported settings.
3. Bound retries, fallbacks, rate limits and spending across the entire request path; record each attempted deployment and the final response identity.
4. Inject synthetic timeouts, rate limits, invalid credentials and budget exhaustion. Check that fallback preserves tool/schema requirements and respects permitted destinations.
5. Compare fixed and adaptive policies on held-out task strata using paired outcomes. Freeze the routing policy before confirmation and retain failures and cost tails.

## Checks and failure handling

- A successful fallback changes the treatment when the model changes. Count failed attempts and duplicate requests in cost and latency; do not infer provider capabilities from a common response envelope.
- Verify one tiny known-answer case before scale-up. Keep finite resource and candidate budgets, record amendments and retain adverse, null and inconclusive results.
- Separate source inspection, analytical checks, synthetic/API execution, measured performance and independent scientific confirmation.

## Deliverable

A routing experiment with an attempt ledger, bounded policy and quality, cost and reliability tradeoffs. Save actual commands, versions, resources, evidence, artifact identities, unresolved alternatives and one next discriminating action.

## Resources

- [Complete task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Study record](templates/study-record.json)
