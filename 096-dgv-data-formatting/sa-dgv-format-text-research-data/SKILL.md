---
name: sa-dgv-format-text-research-data
description: "Use when you need to structure text corpora without losing content, context or annotation alignment."
---

# Format text research datasets

## Inputs and scope

Start from the research question and available data, code and prior decisions. Recover intended use, units, source identities and authorized resources. Infer routine defaults and record them; ask only for indispensable missing intent or access. Read [the scientific contract](references/dgv-scientific-contract.md) and [shared execution contract](references/research-contract.md).

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define document, speaker, turn, paragraph and annotation units with stable IDs.
2. Preserve raw text, encoding and language; specify Unicode, whitespace and markup normalization separately.
3. Record offset conventions and retain raw-to-normalized span mappings where annotations use character positions.
4. Represent metadata and nested annotations in explicit schemas and preserve empty, missing and redacted text as distinct states.
5. Round-trip JSONL or Arrow examples and verify text content, ordering, offsets and linked source identities.

## Checks and failure handling

- Token offsets, Unicode code points, bytes and UTF-16 positions are different coordinate systems; declare and test the convention.
- Preserve original observations, rejected hypotheses, failed candidates and inconclusive results. Diagnose discrepancies within the declared budget and record every scientific or procedural amendment.
- Verify selected documented operations on a tiny case before scale-up. Distinguish source inspection, structural checks, synthetic tests, API execution and independent empirical confirmation.

## Deliverable

A text dataset schema, formatting pipeline, offset policy and validated examples. Include the scientific decision, actual evidence status, artifact identities and next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
- [Formatting and round-trip contract](templates/format-contract.json)
