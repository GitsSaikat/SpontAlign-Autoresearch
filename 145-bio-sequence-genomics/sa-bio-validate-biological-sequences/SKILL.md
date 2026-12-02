---
name: sa-bio-validate-biological-sequences
description: "Use when you need to preserve biological sequence meaning during parsing and transformation."
---

# Validate biological sequences

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define molecular alphabet, strand, organism, reference version and sequence provenance.
2. Parse supported formats while preserving identifiers, qualities, annotations and ambiguity symbols.
3. Check alphabet, length, orientation and missing/invalid records against tiny hand-verifiable sequences.
4. Validate reverse complement, translation or matching under the stated genetic code and biological assumptions.
5. Freeze transformed outputs and retain raw sequences, mappings and rejected-record reasons.

## Checks and failure handling

- A valid string can still represent the wrong strand, genetic code or biological feature. Ambiguous bases are not definite mismatches or confirmed variants.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A sequence/annotation contract and validated transformation ledger. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
