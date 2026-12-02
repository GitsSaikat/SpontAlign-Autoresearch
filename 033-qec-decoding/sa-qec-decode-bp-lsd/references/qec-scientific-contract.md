# QEC scientific execution contract

## Resolve the question and work autonomously within scope

Read existing state, sources, protocols, code and actual outputs. Ask only for missing
scientific intent, access rights, or consequential authorization that cannot be inferred.
Infer routine tools and implementation choices. A broad question is enough to begin
a bounded investigation; a favorable number is not a sufficient scientific objective.

State at least two competing explanations and a discriminating prediction before a
dependent experiment. Prefer exact algebra or tiny exhaustive counterexamples before
expensive Monte Carlo. Use Stim for supported stabilizer circuits, PyMatching for
compatible matching models, Sinter for sampling orchestration, and LDPC for supported
BP/postprocessing decoders. Select the tool after the physical and mathematical task.

If no budget is given, default to a local pilot of at most three task configurations,
2,000 shots per task, one worker, distances 3/5 or at most 9 physical qubits for exhaustive
algebra (not 9-qubit Monte Carlo limits), rounds equal to distance for memory pilots,
and 15 minutes total. Do not enumerate 4^n faults merely because n is allowed; estimate
cost first and use a tiny instance. These are ceilings, not adequate power calculations,
universal experimental designs, or permission for paid compute. Record assumed defaults.

Freeze question, code/circuit, logical conventions, noise, decoder information, metric
units, comparison, independent units, stopping, and budget. Separate code-capacity,
phenomenological, circuit-level, and hardware studies. Keep pilot/tuning data distinct
from fresh confirmation. Diagnose invalid runs before analyzing their apparent benefit.
Record all candidates, failed checks, nulls, discards, timeouts, and negative results.

## Preserve the meaning of the mathematics and measurements

Use declared binary symplectic conventions and GF(2) algebra. Check commutation, rank,
logical anticommutation, and phase constraints where needed. A correction that matches
the syndrome can still fail logically; evaluate the residual modulo the stabilizer or
the true logical observable frame. Do not equate minimum error weight with maximum
probability of a degenerate logical class.

Declare noise priors, correlations, measurement schedules, boundaries, lookahead,
calibration, and side information visible to every decoder. Hidden faults and true
logical labels are evaluation references, never inference inputs unless specifically
granted by the task. Preserve original circuits and exact/noisy model approximations.
Check graphlike representability instead of silently deleting hyperedges/correlations.

Report shots and failures with the actual denominator and units. Separate per-shot,
per-round, per-logical-qubit, and joint failure. Zero failures implies an uncertainty
bound, not zero true rate. Fixed-shot binomial intervals are not automatically valid
for target-error stopping, importance weights, correlated samples, or postselection.
Report acceptance and unconditional resources for any discarded samples.

Distinguish a finite-size crossing from an asymptotic threshold, a heuristic distance
search from an optimality proof, and memory performance from full fault-tolerant
computation. Separate construction/preprocessing, batch throughput, online latency,
tail latency, memory, and accelerator cost. Do not claim a mechanism from a score alone.

## Learn, verify, and conclude

After a result, update competing explanations and seek counterevidence. Use ablations,
independent tiny references, stronger baselines, and fresh conditions when they can
change the conclusion. If evidence is sufficient, conclude at its supported scope;
if budget is exhausted or inputs invalid, stop with a precise resumable handoff.
Do not create recurring jobs, contact people, publish, use protected data, or spend on
hardware merely because a skill was loaded. Follow the shared research contract too.

Autonomous discovery is the intended scientific workflow, not a guaranteed capability.
Separate observed evidence, interpretation, proposed studies, and unverified claims.

## Supported procedure selection

Choose operations, API signatures, examples and mathematical definitions that appear in the bundled task references. Match one coherent toolchain and backend configuration. Execute a tiny reference case, verify its outputs and continue within the documented procedure. Use recorded inputs and exact arithmetic or checked proofs to derive new scientific results. Preserve hypotheses, numerical checks, protected data and evidence status throughout the study.
