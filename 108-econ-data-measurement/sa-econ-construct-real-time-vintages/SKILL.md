---
name: sa-econ-construct-real-time-vintages
description: "Use when you need to reconstruct information available at an economic decision date."
---

# Construct real-time economic vintages

## Inputs and scope

Start from the economic question, available data/code, institutions and prior decisions. Infer routine defaults and record them. Ask only for indispensable intent, access or authorization. Read [the economics scientific contract](references/econ-scientific-contract.md) and [shared execution contract](references/research-contract.md). Define affected people and the decision that this study could change.

Read [the method decision card](references/method-decision-card.md) before choosing the design, estimand or computational method.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Keep reference period, publication time, retrieval time, vintage and forecast origin as distinct fields.
2. Construct as-of joins that include only releases and revisions known by each origin; preserve ragged edges and release calendars.
3. Check a few series-origin pairs manually against archived releases, including revised and delayed observations.
4. If historical vintages are unavailable, label the exercise revised-data retrospective evaluation and quantify feasible sensitivity.
5. Freeze the information set for every origin before fitting, imputation, feature selection or forecast comparison.

## Checks and failure handling

- Observation dates alone do not establish availability. A later downloaded series does not reconstruct an earlier vintage.
- Run a tiny supported case before scale-up, preserve all failed and unfavorable outcomes, and diagnose discrepancies within a finite budget. Read the source coverage notes before inferring implementation support.
- Keep observations, causal assumptions, simulated predictions and normative welfare choices separately labeled. Examine subgroup losses and access burdens even when aggregate outcomes improve.

## Deliverable

An origin-by-series availability ledger and explicitly classified forecast dataset. Include actual execution and evidence status, artifact identities, distributional implications, unresolved alternatives and the next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Economic study record](templates/study-record.json)
- [Policy options record](templates/policy-options.json)
