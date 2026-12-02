---
name: sa-qkd-model-cv-protocols
description: "Use when you need to define a CV-QKD model with explicit normalization and trust conventions."
---

# Model continuous-variable QKD

## Inputs and scope

Modulation, detection method, covariance data, reconciliation direction, and noise convention. Read [the QKD scientific contract](references/qkd-scientific-contract.md) and [shared research contract](references/research-contract.md). Recover prior choices and infer routine defaults; ask only for indispensable missing intent, access, or authorization.

Select the documented operations and supplied mathematical foundations needed for this task. Complete the supported subproblem before extending the study.

Read [documented scope](references/documented-scope.md) and choose the supported operation that answers the scientific question.

## Workflow

1. Declare quadrature and shot-noise units, modulation distribution, homodyne/heterodyne model, and input/output-referred noise.
2. Separate channel excess noise from trusted detector/electronic noise and justify every trusted subtraction.
3. Check covariance physicality and numerical conditioning under the chosen vacuum convention.
4. Match the security theorem to Gaussian/discrete modulation, attack class, energy/dimension control, and finite/asymptotic regime.
5. Compare rates only after aligning beta, loss, sample size, efficiency, and normalization; test sensitivity to calibration uncertainty.

## Checks and failure handling

- Gaussian and discretely modulated protocols do not inherit identical security formulas.
- Positive asymptotic beta*I_AB minus Holevo is not automatically a finite-block certificate.
- Preserve counterexamples, failed invariants, aborts, and inconclusive outcomes. Diagnose a minimal case within the retry budget before making downstream claims.

## Deliverable

CV conventions, covariance/physicality checks, theorem mapping, and calibration sensitivity. Separate observations/proofs, interpretation, proposed work, and unresolved assumptions. Record the next scientific decision.

## Resources

- [Task-local exact source excerpts](references/source-excerpts.json)
- [Source reading guide](references/source-notes.md)
- [Scientific study record](templates/study-record.json)
