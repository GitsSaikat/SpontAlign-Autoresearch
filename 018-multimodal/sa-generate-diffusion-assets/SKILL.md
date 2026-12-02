---
name: sa-generate-diffusion-assets
description: "Use when you need to generate or edit synthetic images with a compatible diffusion pipeline."
---

# Generate diffusion research assets

## Inputs and scope

Model/vae/adapter identities, prompts, conditioning images and rights, output dimensions, seeds, and purpose. Read [the research contract](references/research-contract.md) before execution. Resolve missing required inputs from existing project files; choose the supported subtask using the available inputs.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Choose a compatible pipeline and record scheduler, steps, guidance, precision, and image preprocessing.
2. For edits, define the mask/conditioning and intended preserved regions before generation.
3. Generate a small batch and inspect artifacts, dimensions, conditioning fidelity, and unintended changes.
4. Save outputs with complete generation metadata and clearly identify synthetic assets in research datasets or figures.

## Checks and failure handling

- Keep numerical plots, exact diagrams, and empirical evidence grounded in deterministic source data rather than generated imagery.
- Do not disable safeguards as a default optimization or treat generated examples as independently observed results.
- If a check fails, retain diagnostics, isolate the cause, and repeat only the affected small check within the declared retry budget. Mark unresolved outputs unvalidated.

## Deliverable

Generated images, reproducible recipe, edit/quality checks, and synthetic-data provenance. Record the checks executed and their evidence.

## Resources

- [references/advanced-usage.md](references/advanced-usage.md)
- [Execution and evidence contract](references/research-contract.md)
- [Supporting research guide](references/seed-guide.md)
- [references/troubleshooting.md](references/troubleshooting.md)
