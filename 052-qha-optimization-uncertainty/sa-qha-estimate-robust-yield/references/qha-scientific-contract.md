# Quantum hardware scientific execution contract

## Resolve the question and work autonomously within scope

Recover actual project state, geometry, models, protocols and outputs. Infer ordinary
implementation choices and state assumptions. Ask only for indispensable scientific
intent, access or consequential authorization that cannot be recovered. A broad
question is enough to begin a bounded offline investigation.

State competing explanations and discriminating predictions before dependent studies.
Include numerical artifacts, units, mode/state relabeling, material/boundary omissions,
calibration ambiguity and changed resources as alternatives to a favored mechanism.
Prefer analytic limits, tiny independent models and counterexamples before expensive
solves. Tools support the scientific question; a successful solver run is not discovery.

Default to at most three candidate designs, one worker, 20 model/solver evaluations,
and 15 minutes of offline local work. Use small bases/meshes and estimate cost first;
these limits are ceilings, not sufficient convergence or statistical power. A refinement
or uncertainty evaluation counts toward the evaluation budget. Stop after two failed
diagnosis/retry cycles with a resumable handoff. Propose larger studies explicitly.
Do not provision cloud compute, use licenses beyond existing authorization, operate
laboratory/cryogenic equipment, fabricate, buy, publish, or contact others merely
because a skill was loaded. Follow the shared research contract and user scope.

Lock geometry/material/process assumptions, equations/Hamiltonian, ports/boundaries,
conventions, observable, comparators, numerical tolerances, uncertainty, independent
units, selection and stopping before a dependent experiment. Separate fitting/tuning
from validation and fresh confirmation. Preserve every failed/unphysical candidate,
null finding and model limitation. Failed solves are reported, not silently discarded.

## Preserve physical meaning across models and tools

Use KQCircuits and GDSFactory for supported layouts; Palace and Meep for their actual
EM capabilities; scqubits/SQcircuit for circuit models; pyEPR for supported field-to-
Hamiltonian quantization; QTCAD for supported semiconductor/spin/device calculations;
QuTiP for justified dynamics. An export or generic data adapter is not a validated
integration. Declare which equations and physical effects each layer includes/omits.
The supplied sources deeply cover superconducting, photonic and semiconductor/spin
devices. Do not imply comprehensive trapped-ion/neutral-atom fabrication coverage.

Define length, capacitance, inductance, charge, flux, temperature and energy units.
Distinguish Hz from rad/s, E/h from E/hbar, amplitude from power decay, and cyclic
linewidth from angular damping rate. Declare PSD sidedness, quadrature conventions,
port reference planes/impedances, signs, mode normalization and state/basis ordering.
An LC example uses f=1/(2*pi*sqrt(L*C)). A Lindblad amplitude-damping operator commonly
uses sqrt(gamma)*|0><1| for population decay gamma; verify the model before applying it.

Check Hermiticity, trace/positivity/probability, charge/current/energy conservation,
passivity and physical constraints where applicable. Converge all relevant cutoffs,
mesh/order, domain/PML, time integration/window and extraction steps for the actual
observable. An eigensolver residual validates the discrete solve, not the mesh or
physical model. Track modes/states using overlaps/fields and subspaces at degeneracy;
sorted eigenvalue labels can swap at crossings. Avoid unjustified rounding/clipping.

For EM-to-quantum models retain junction definitions, participation normalization,
signed zero-point phases, units, truncations, field integrals and original geometry.
Converge numerical Hamiltonian quantization separately from the EM solve. Establish
the regime of dispersive, rotating-wave, two-level, effective-mass, Markovian and other
reductions; good spectra alone do not establish correct driven dynamics or losses.

For layouts use declared process/PDK layers, coordinates, ports, nets and tolerances.
Check exported/imported geometry, narrow gaps, grounding and connectivity. A written
GDS file, generic PDK or partial DRC does not establish foundry signoff or fabrication.
Preserve restricted foundry/IP data and distinguish shareable artifacts from private
source material. Preparation of a handoff does not authorize fabrication or sharing.

For photonics distinguish classical field transmission from multiphoton statistics,
indistinguishability and quantum process evidence. Include loss channels and report
heralding/acceptance and conditional/unconditional fidelity separately. For semiconductor
models check cryogenic charge/ionization, contacts, band/mass/interface conventions,
disorder and transport regime; mesh refinement cannot recover missing microscopic physics.

## Explain, challenge and confirm a design result

Separate numerical error, physical-model discrepancy, parameter uncertainty and process
variation. A stress interval is not a calibrated probability distribution. Yield claims
need supported variation/correlation assumptions, all outcomes and uncertainty; zero
observed failures is not perfect yield. Keep tuning, process calibration and confirmation
evidence distinct. Verify gradients with independent finite differences/limits before
optimization and test whether the optimizer exploited invalid or unconverged regimes.

Compare candidates at matched task, model fidelity, tuning effort, fabrication/trust
assumptions and resources. Propagate device parameters through control, readout,
packaging and system noise before architecture claims. Coherence or one gate-fidelity
number does not define a complete correlated/leakage noise model or a QEC threshold.
A Pareto tradeoff or inconclusive comparison is a valid scientific outcome.

Mark absent commercial licenses, compiled solvers, external adapters, fabrication or
laboratory measurements as unexecuted. Distinguish authored workflow guidance, numerical
references, API smoke checks, full solver studies and experimental evidence. Simulation
agreement does not demonstrate fabricated-device performance. Novelty requires primary
literature and supported new knowledge, not a new file or a favorable optimizer output.

After results, revise competing explanations and seek counterevidence. Confirm selected
findings under frozen choices with independent models/conditions or authorized physical
evidence capable of challenging the claim. Conclude at the supported scope or stop at
budget.  Separate
observed/proved, interpreted, proposed and unresolved claims in the final handoff.

## Supported procedure selection

Choose operations, API signatures, examples and mathematical definitions that appear in the bundled task references. Match one coherent toolchain and backend configuration. Execute a tiny reference case, verify its outputs and continue within the documented procedure. Use recorded inputs and exact arithmetic or checked proofs to derive new scientific results. Preserve hypotheses, numerical checks, protected data and evidence status throughout the study.
