# Documented task scope

Define task strata, required model capabilities, data handling requirements and success, latency and total-cost endpoints before choosing a router. Map allowed deployments to explicit provider and model identities. Read the retained router configuration and retry-policy implementation before selecting supported settings. Bound retries, fallbacks, rate limits and spending across the entire request path; record each attempted deployment and the final response identity. Inject synthetic timeouts, rate limits, invalid credentials and budget exhaustion. Check that fallback preserves tool/schema requirements and respects permitted destinations. Compare fixed and adaptive policies on held-out task strata using paired outcomes. Freeze the routing policy before confirmation and retain failures and cost tails.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `litellm:1`: litellm/proxy/example_config_yaml/adaptive_router_example.yaml (definition).
- `litellm:2`: litellm/router.py (definition).
- `litellm:3`: litellm/proxy/auth/fallback_budget.py (definition).
- `litellm:6`: litellm/proxy/hooks/batch_rate_limiter.py (definition).
- `litellm:8`: litellm/litellm_core_utils/get_retry_from_policy.py (definition).
- `litellm:9`: litellm/exceptions.py (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
