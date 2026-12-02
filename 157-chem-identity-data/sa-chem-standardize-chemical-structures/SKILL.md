---
name: sa-chem-standardize-chemical-structures
description: "Use when you need to preserve molecular identity through structure parsing and normalization."
---

# Standardize chemical structures

## Inputs and scope

Recover the chemical question, system/state definitions, physical conditions, existing evidence, code/data and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the chemistry scientific contract](references/chem-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this work could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define the intended entity and justified salt, protonation, tautomer and stereochemical policies.
2. Parse structures while retaining raw records, identifiers, atom maps and original conventions.
3. Audit valence, aromaticity, disconnected fragments, mixtures, duplicates and conflicting annotations.
4. Test small known structures and round trips for stereochemical and chemical-identity preservation.
5. Freeze mappings and retain uncertain or invalid entries rather than silently repairing them.

## Checks and failure handling

- Canonical strings do not resolve every chemical identity ambiguity, and conversion can change perceived bonds or stereochemistry.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; permit at most two diagnosed retries per new configuration within the total budget. Retain failed, adverse and inconclusive outcomes and protocol amendments.
- Separate chemical identity/conventions, source/API correctness, numerical verification, sampling, physical-model adequacy and independent experimental confirmation. Preserve preparation-level replication and the uncertainty attached to the actual claim.

## Deliverable

A validated structure ledger and explicit standardization rules. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Chemical study record](templates/study-record.json)
- [Chemical model and measurement record](templates/chemical-model.json)
