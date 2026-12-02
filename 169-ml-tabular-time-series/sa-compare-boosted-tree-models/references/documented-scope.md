# Documented task scope

Define the prediction decision time, independent unit, target, utility metric and a simple baseline. Match row, group, query or time splits to deployment. Construct training and development data with explicit missing-value, categorical and ranking-group semantics. Check label availability and group disjointness before tuning. Compare documented XGBoost and LightGBM configurations under matched search budgets; choose early stopping and custom objective/metric conventions using development data only. Inspect loss-versus-utility disagreements, calibration, tail and group outcomes, runtime and memory. Use CPU/GPU modes only where documented and compare output tolerances. Freeze preprocessing, selected iteration and model before held-out evaluation. Compare paired effects and practical uncertainty; retain null comparisons and serialize a verified model.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `xgboost:1`: doc/parameter.rst (definition).
- `xgboost:4`: doc/tutorials/learning_to_rank.rst (definition).
- `xgboost:7`: doc/tutorials/custom_metric_obj.rst (definition).
- `xgboost:9`: demo/guide-python/cross_validation.py (definition).
- `xgboost:12`: doc/tutorials/model.rst (definition).
- `lightgbm:1`: docs/Parameters.rst (definition).
- `lightgbm:2`: docs/Parameters-Tuning.rst (definition).
- `lightgbm:3`: docs/GPU-Targets.rst (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
