# Documented task scope

Profile the end-to-end workload and state the mathematical operation, shape, stride, dtype, device and numerical tolerance contract. Keep a trusted reference and target speedup metric. Derive data movement, arithmetic intensity and numerical behavior before choosing a vector, fused reduction, layer normalization or persistent matrix-multiplication pattern. Implement the smallest retained Triton pattern that addresses the measured bottleneck. Verify masked tails, non-power-of-two dimensions, strides and precision on tiny adversarial shapes. Tune launch or layout choices on development shapes with bounded autotuning. Separate compilation and warm-up from synchronized repeated timing and report memory and end-to-end effects. Freeze the selected kernel before held-out shape and device checks. Compare correctness and performance distributions with the reference, then ablate fusion or layout changes to test the optimization hypothesis.

Read complete retained units by source identity in `source-excerpts.json` before choosing API arguments. Match the installed package and component to the recorded pin; choose an explicitly defined operation and verify one small case before scale-up. Keep separately pinned components distinct.

## Available definitions

- `triton:1`: python/tutorials/01-vector-add.py (definition).
- `triton:2`: python/tutorials/02-fused-softmax.py (definition).
- `triton:3`: python/tutorials/09-persistent-matmul.py (definition).
- `triton:4`: python/tutorials/05-layer-norm.py (definition).
- `triton:5`: python/triton/runtime/autotuner.py (definition).
- `triton:6`: python/tutorials/gluon/02-layouts.py (definition).
- `triton:7`: python/triton/_C/libtriton/linear_layout.pyi (definition).

Report checks actually executed and preserve the evidence for failures, null effects and alternative explanations.
