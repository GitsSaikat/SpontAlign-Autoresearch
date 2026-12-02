---
name: sa-dgv-detect-and-transform-personal-data
description: "Use when you need to inspect and transform sensitive text and structured fields."
---

# Detect and transform personal information

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define sensitive entity categories, languages, contexts and linkage risks for the intended use.
2. Use documented recognizers and custom patterns on labeled positive/negative examples.
3. Apply chosen redaction, replacement or reversible operators with explicit key/mapping handling.
4. Measure missed and over-redacted entities by language and data slice.
5. Evaluate whether transformed records retain task meaning and whether remaining quasi-identifiers enable linkage.

6. When this task uses the supplied agent, security or predictive methods, read [the documented extension](references/agent-security-documented-scope.md). Select Presidio recognizers and transformations for the actual language and entity types. Evaluate span/entity precision and recall on labeled development and untouched test text, inspect false negatives, and recheck residual sensitive content after transformation.

## Checks and failure handling

- Removing detected names alone does not anonymize a dataset; preserve the scope of the detection and linkage assessment.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A sensitive-data policy, recognizer evaluation and traceable transformation record. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)

- [Agent/security task sources](references/agent-security-source-excerpts.json)
- [Agent/security source-use record](references/agent-security-source-use.json)
- [Agent/security documented definitions](references/agent-security-documented-definitions.json)
- [Agent/security source attribution](references/agent-security-source-attribution.json)
