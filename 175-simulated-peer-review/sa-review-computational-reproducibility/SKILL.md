---
name: sa-review-computational-reproducibility
description: "Use when you need to assess whether code, data and reported computations support reproducibility claims."
---

# Review computational reproducibility

## Inputs and scope

Recover the authorized manuscript, supporting evidence, target venue, article type and round from the current project. Ask for an unknown target before venue-specific calibration: "Which journal or conference are you targeting?" Inventory evidence while waiting. Read [the simulation contract](references/review-contract.md), [documented scope](references/documented-scope.md) and [execution contract](references/research-contract.md). Preserve methods, experiments, numbers, conclusions and research locks.

## Workflow

1. Inventory the manuscript, code, data access, environments, seeds and artifact identities. Separate claims of repeatability, replicability and access.
2. Read the relevant implementation paths and compare them with the methods and reported outputs; source inspection alone is not execution.
3. Choose a bounded known-answer or reproduction check only within authorized compute and data access. Preserve original artifacts and research locks.
4. Record actual commands, versions, outcomes and diagnostics, including failed or unperformed checks. Verify that notebooks or tests evaluate the claim they purport to establish.
5. Identify the minimum reproducibility fix for an affected claim, separating missing instructions from scientific invalidity and optional engineering polish.

## Checks and failure handling

- Label every report and outcome "Simulated peer review". Ground each retained objection in an exact anchor, a stated problem and the minimum sufficient remedy.
- Keep essential issues separate from optional improvements, necessity separate from severity, and independent review separate from later discussion.
- Give honest negative findings fair credit. Missing evidence is not assessed; do not invent flaws, numerical results, misconduct allegations or completed checks.
- Preserve the scientific record and verify actual revisions before closing an issue. Keep verdicts proportionate to evidence and the verified venue criteria.

## Deliverable

A reproducibility evidence record separating source inspection, bounded execution and unassessed scientific outcomes. Record artifact identities, checked evidence, role visibility, unresolved items and the next discriminating action.

## Resources

- [Simulation plan](templates/simulation-plan.json)
- [Issue ledger](templates/issue-ledger.json)
- [Role report](templates/role-report.json)
- [Response record](templates/response-record.json)
- [Task source excerpts](references/source-excerpts.json)
- [Source-use record](references/source-use.json)
- [Documented definitions](references/documented-definitions.json)
- [Source attribution](references/source-attribution.json)
- [Structured review checklist](references/structured-review-checklist.md)
- [Reviewer prompt packet](templates/reviewer-prompt.md)
- [Editor prompt packet](templates/editor-prompt.md)
