---
name: sa-qha-analyze-loss-noise
description: "Use when you need to connect microscopic or phenomenological noise models to coherence and device tradeoffs."
---

# Analyze superconducting loss and noise

## Inputs and scope

Noise spectra, loss channels, participation estimates, operating points, and calibration uncertainty. Read [the hardware scientific contract](references/qha-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Specify one/two-sided PSD, Hz/rad-per-second conventions, coupling operators, temperature, and approximations.
2. Separate dielectric/conductor/radiative/Purcell/quasiparticle channels and measured versus assumed parameters.
3. Check matrix elements, spectral-density units, thermal detailed balance, and rate positivity in a tiny reference.
4. Quantify sensitivity and correlated uncertainties rather than treating a single nominal loss tangent as measured truth.
5. Compare predicted trends with independent conditions and state missing loss mechanisms and limits of coherence claims.

## Checks and failure handling

- Summing inverse lifetimes requires compatible channel/model assumptions.
- Frequency agreement alone does not validate a loss model or a T1 prediction.
- Preserve counterexamples, failed solves and inconclusive results. Diagnose a minimal case within the retry budget before downstream claims.

## Deliverable

Noise/participation ledger, unit/rate checks, coherence uncertainty, and discriminating validation. Separate observations/proofs, interpretation, proposed work and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
