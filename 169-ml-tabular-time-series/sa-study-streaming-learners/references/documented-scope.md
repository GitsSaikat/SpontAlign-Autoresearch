# Documented task scope

Define event time, feature availability, label delay, the independent stream and the decision loss. Keep a fixed chronological stream and delayed-label schedule. Build a River pipeline with explicit state updates. Predict each event before using its label for learning; inspect the retained progressive-validation behavior for delayed observations. Compare a fixed model, an online learner and a simple adaptive baseline under the same feedback schedule, memory and time budgets. Choose a monitored statistic and a documented detector such as ADWIN. Separate drift alerts from confirmed predictive degradation and specify adaptation before seeing final outcomes. Evaluate cumulative and windowed loss, alert delay, false alarms, recovery cost and subgroup outcomes on untouched streams; replay known synthetic shifts to test the proposed explanation.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `river:2`: river/evaluate/progressive_validation.py (definition).
- `river:3`: docs/introduction/getting-started/concept-drift-detection.ipynb (definition).
- `river:4`: river/drift/adwin.py (definition).
- `river:7`: docs/recipes/pipelines.ipynb (definition).
- `river:8`: river/compose/pipeline.py (definition).
- `river:9`: river/stream/qa.py (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
