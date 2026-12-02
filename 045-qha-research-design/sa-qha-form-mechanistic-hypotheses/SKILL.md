---
name: sa-qha-form-mechanistic-hypotheses
description: "Use when you need to turn a device observation into testable physical and numerical explanations."
---

# Form hardware mechanism hypotheses

## Inputs and scope

Unexpected frequency, loss, coupling, transport, yield, or control result with provenance. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Express the observation in measured quantities and explicit units without accepting its explanation.
2. Contrast physical mechanisms with mesh/basis artifacts, port normalization, changed materials, and calibration or fitting errors.
3. Derive a distinct scaling, symmetry, limiting case, or perturbation signature for each explanation.
4. Choose interventions that preserve all other relevant geometry, operating point, and resources; identify observable versus latent quantities.
5. Rank investigations by expected ability to change the conclusion and update explanations after the result, including null outcomes.

## Checks and failure handling

- Several models may fit the same spectrum or transmission curve.
- A score improvement alone does not identify a mechanism.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Competing mechanisms, discriminating predictions, identifiability limits, and prioritized experiment. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
