---
name: sa-qha-infer-circuit-spectra
description: "Use when you need to fit superconducting circuit parameters while testing identifiability and model adequacy."
---

# Infer circuits from spectra

## Inputs and scope

Synthetic/authorized spectroscopy, operating points, noise/covariance, and candidate circuit models. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Define transitions and measurement selection, including uncertain state assignment and calibration offsets.
2. Compare competing circuit/noise models using identifiable combinations rather than assuming every parameter is recoverable.
3. Fit within physically and process-supported bounds, retaining residuals and alternative optima.
4. Check basis convergence, state tracking, sensitivity, and held-out flux/power/transition predictions.
5. Propagate parameter uncertainty into design decisions and propose the next measurement that best distinguishes surviving models.

## Checks and failure handling

- A low training residual does not establish a unique microscopic circuit.
- Avoid relabeling eigenstates by sorted index alone near avoided crossings.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Fit provenance, parameter/identifiability evidence, held-out residuals, and discriminating measurement plan. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
