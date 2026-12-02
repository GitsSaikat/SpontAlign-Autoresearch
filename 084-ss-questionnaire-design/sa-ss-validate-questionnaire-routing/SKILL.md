---
name: sa-ss-validate-questionnaire-routing
description: "Use when you need to verify eligibility, skip logic and variable semantics before fielding an instrument."
---

# Validate questionnaire routing and codebooks

## Inputs and scope

Start from the researcher’s question and available project materials. Recover the population, unit, prior decisions, authorized resources and relevant evidence. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/ss-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Represent items with stable IDs, types, explicit answer codes, routing rules and terminal states.
2. Enumerate valid answers and distinguish structural skips, refusal, unknown and observed values.
3. Check referenced item IDs, duplicate IDs, unreachable items, cycles and termination using the bundled routing checker.
4. Exercise every route with synthetic cases, including ineligible respondents and missing answers; inspect text and answer order separately.
5. Freeze the instrument and codebook together and retain a route-coverage report for the fielding system implementation.

## Checks and failure handling

- The bundled checker verifies the explicit routing graph; test actual fielding-system conditions and display behavior with its exported instrument.
- Preserve original observations, rejected explanations and all completed outcomes. Diagnose discrepancies within the declared budget and record changes to the question, measurement or assumptions.
- Verify the selected documented operation on a small case before scale-up. Keep simulated, source-inspected, structurally checked and actually executed evidence separately labeled.

## Deliverable

A checked instrument specification, synthetic route cases, codebook and routing evidence. Include the evidence status, source/analysis identities, decision record and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Questionnaire methodological anchors](references/questionnaire-methods.md)
- [Routing checker](scripts/check_routing.py): run `python scripts/check_routing.py templates/routing-example.json` from this bundle.
- [Explicit routing example](templates/routing-example.json)
