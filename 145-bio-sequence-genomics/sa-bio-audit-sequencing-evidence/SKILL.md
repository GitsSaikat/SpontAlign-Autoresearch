---
name: sa-bio-audit-sequencing-evidence
description: "Use when you need to assess read-level support for a genomic observation."
---

# Audit sequencing evidence

## Inputs and scope

Recover the biological question, organism/context, existing evidence, code/data, prior decisions and resource budget. Infer routine defaults and record assumptions; ask only for indispensable intent, access or authorization. Read [the biology scientific contract](references/bio-scientific-contract.md), [shared execution contract](references/research-contract.md) and [method decision card](references/method-decision-card.md). Define the explanation or scientific decision this study could change.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define reference, assay, library preparation, expected ploidy and the observation being evaluated.
2. Inspect alignment flags, mapping/base qualities, duplicates, coverage, strand and read-position patterns.
3. Check ambiguous mappings, contamination, batch artifacts and local sequence context on representative loci.
4. Compare support under prespecified quality thresholds without selecting the most favorable configuration.
5. Report supported sequence evidence separately from genotype certainty, functional effect and biological mechanism.

## Checks and failure handling

- Read depth is not independent organism replication, and a pileup alone is not a validated variant-calling procedure.
- Verify a tiny supported case before scaling. Declare time, memory, candidate and precision caps; allow at most two diagnosed retries per new configuration within the total budget. Preserve failed, adverse and inconclusive results and record amendments.
- Keep biological and technical replication distinct. Separate source/API correctness, numerical verification, assay validity, association, causal identification and independent mechanistic confirmation.

## Deliverable

A read-support audit with artifact alternatives and uncertain loci. Save actual commands, versions, resources, raw evidence, artifact identities, uncertainty, unresolved alternatives and one next discriminating action.

## Resources

- [Exact task source excerpts](references/source-excerpts.json)
- [Task source reading guide](references/source-notes.md)
- [Biological study record](templates/study-record.json)
- [Mechanism and measurement record](templates/biological-model.json)
