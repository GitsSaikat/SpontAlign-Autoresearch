# Documented task scope

Specify adversary knowledge, query access, permitted perturbations, target behavior and evaluation population before choosing an ART attack. Wrap the frozen estimator with correct input bounds, preprocessing and label conventions. Establish clean performance and an independent attack-success predicate. Select the retained BoundaryAttack, HopSkipJump or SquareAttack implementation according to access and perturbation assumptions. Verify a tiny controlled case before a bounded sweep. Compare attacked and benign controls at matched distortion and query budgets, counting attempted, successful, invalid and exhausted cases explicitly. Evaluate candidate defenses on fresh data and attack seeds. Inspect preprocessing and gradient or query artifacts, then test a distinct retained attack where its threat model is comparable.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `adversarial_robustness_toolbox:4`: examples/mnist_poison_detection.py (definition).
- `adversarial_robustness_toolbox:34`: art/attacks/evasion/boundary.py (definition).
- `adversarial_robustness_toolbox:50`: art/attacks/evasion/hop_skip_jump.py (definition).
- `adversarial_robustness_toolbox:71`: art/attacks/evasion/square_attack.py (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
