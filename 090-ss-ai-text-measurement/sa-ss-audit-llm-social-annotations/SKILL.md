---
name: sa-ss-audit-llm-social-annotations
description: "Use when you need to validate automated annotations before using them in social conclusions."
---

# Audit LLM-generated social annotations

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Freeze the codebook, model identity, prompt, decoding settings and permitted context.
2. Create reference cases spanning prevalence, rare categories, languages, subgroups and ambiguous material.
3. Use independent human labels with documented disagreement and adjudication.
4. Measure category and subgroup errors, abstention and instability under meaning-preserving perturbations.
5. Freeze the accepted annotation procedure and propagate measured coding error into downstream sensitivity studies.

## Checks and failure handling

- LLM agreement with another run of the same model is not independent reference validity; keep synthetic labels out of human-reference counts.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

An annotation audit, confusion/error tables, prompt lineage and downstream error scenarios. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
