# Documented task scope

Define the artifact producer, provenance, expected estimator types, dependency versions and permitted loading environment before opening a model. Inspect the file structure and get_untrusted_types output through the retained skops interface without automatically trusting all reported types. Review each proposed type against the expected model and producer. Record an explicit, minimal trust decision; isolate inspection from valuable credentials and data. Load an approved artifact in the declared environment and compare predictions, preprocessing, shapes and numerical tolerances against fixed producer-side fixtures. Test a rejected type and a changed artifact identity. Bind export, approval and round-trip results to the exact file hash and environment.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `skops:1`: docs/persistence.rst (definition).
- `skops:2`: skops/io/_persist.py (definition).
- `skops:3`: skops/io/_trusted_types.py (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
