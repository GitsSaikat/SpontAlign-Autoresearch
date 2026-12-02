---
name: sa-dgv-record-generation-and-curation-lineage
description: "Use when you need to make generated and curated datasets auditable and replayable."
---

# Record generation and curation lineage

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Assign stable source, recipe, generation-run, record and version identities.
2. Link raw inputs, prompts, model revisions, decoding, validators and filters to each output.
3. Preserve raw/parsed/repaired/rejected records as distinct states.
4. Record dataset fingerprints and actual commands with protected input access respected.
5. Build a manifest that reproduces transformations and distinguishes collected examples from executed runs.

## Checks and failure handling

- A fingerprint identifies a computational artifact; it does not establish source truth, consent or scientific validity.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A provenance graph, state-transition ledger and replayable dataset manifest. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
