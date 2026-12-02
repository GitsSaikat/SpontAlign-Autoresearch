# Documented task scope

Define what an anomaly means operationally, the independent unit, decision time, available labels and costs of missed versus false alerts. Freeze the scoring model and fit transformations using development data. Verify score direction and the retained PyOD threshold wrapper behavior on a tiny labeled fixture. Compare documented threshold strategies with a simple quantile or labeled validation baseline under a fixed alert budget. Treat contamination settings as assumptions to test. Audit threshold stability across resamples, prevalence shifts, groups and time periods; report precision/recall where labels support them and alert volume otherwise. Freeze the score model and threshold before independent assessment. Preserve unresolved alerts for adjudication and distinguish exploratory outliers from confirmed events.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `pyod:4`: pyod/test/test_contamination_diagnostics.py (definition).
- `pyod:5`: docs/thresholding.rst (definition).
- `pyod:6`: examples/threshold_example.py (definition).
- `pyod:7`: pyod/models/thresholds.py (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
