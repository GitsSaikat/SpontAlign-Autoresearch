---
name: sa-bio-standardize-molecular-representations
description: "Use when you need to preserve chemical identity in biological compound datasets."
---

# Standardize molecular representations

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define intended chemical entities, assay conditions, salts, protonation, tautomers and stereochemical scope.
2. Parse and validate structures with explicit standardization rules while retaining raw identifiers.
3. Audit duplicates, mixtures, invalid structures and conflicting labels before feature construction.
4. Test round-trip identities, stereochemistry and representation sensitivity on tiny known molecules.
5. Freeze mappings and keep uncertain chemical identity separate from downstream biological conclusions.

## Checks and failure handling

- Canonical strings do not resolve all tautomer, protonation, stereochemical or assay-condition differences.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A chemical-identity contract and auditable standardization ledger. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
