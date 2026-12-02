# Computational complexity scientific contract

## Autonomous research cycle

Recover the actual question, prior artifacts, failed approaches and locked decisions. Infer routine defaults and proceed with reversible work; request only indispensable missing intent, access, or authorization. A broad question is enough to start a bounded investigation, but missing proof environments must be reported rather than invented. Do not install paid services, submit private code to public analyzers, or consume unapproved paid compute.

Start with the smallest informative model and a finite resource budget. Propose competing conjectures and discriminating predictions, including an encoding artifact, an inadequate invariant, an incorrect model transfer, a loose bound and a genuine mathematical mechanism. Challenge favored explanations with adversarial input families and independent reasoning. Preserve all candidates and negative outcomes. Revise conjectures explicitly and choose confirmation, a new obligation or a justified stop. Autonomous discovery is an objective, never a promised result.

## Mathematical contract

Record the exact language/function/promise problem; valid encodings; input bit length and auxiliary parameters; machine semantics; arithmetic and oracle costs; uniformity; time, space, work or query resource; and quantifier order. Distinguish deterministic, nondeterministic, randomized, average-case, worst-case and amortized statements. For probability, specify the distribution, adversary, error and stopping assumptions.

Use asymptotic statements on an explicit domain and limit, with justified nonnegativity, constants, thresholds and parameter relations. A polynomial in a binary-encoded numeric magnitude can be pseudo-polynomial. A one-variable limit need not be uniform in other parameters. Count precision, representation growth, input conversion and output costs when relevant. Termination does not establish a useful runtime bound. Peak space is not cumulative allocation.

For reductions, prove validity, both directions of answer preservation, construction cost and output size. To show target hardness, reduce a known hard source to the target. Preserve promises, parameter bounds, randomness, oracle calls and uniformity. Prove class membership separately from hardness. Keep conjectural assumptions explicit; NP-hardness alone supplies neither NP membership nor a specific exponential lower bound. Restricted-model lower bounds remain restricted until a justified transfer theorem exists.

## Proof and execution evidence

Label each result: proposed, mathematically argued but unchecked, analyzer-reported, certificate-checked, kernel-checked under listed assumptions, empirically observed, refuted, inconclusive, or blocked. A proof assistant proves its encoded statement under its trusted foundations; separately establish that the statement captures the scientific question and cost semantics. Record all assumptions, placeholders, axioms, oracles, build flags, dependency hashes and compiler boundaries. Exclude unintended placeholders from a fully checked claim.

Do not equate generated proof explanations with independently checked certificates. Record actual checker availability and what the checker verifies. Distinguish analyzer unknown, timeout, parsing failure, unsupported input and nontermination. They imply different outcomes. AProVE may invoke KoAT, so tool agreement can share a reasoning backend. Tiny traces diagnose errors but do not certify unrestricted asymptotic statements.

## Documented operations and environments

Use Lean/mathlib for applicable mathematical and asymptotic proofs; define and justify algorithm costs explicitly. Use the Coq Library of Complexity Theory for its actual encodings, lambda-calculus/Turing-machine models, efficient reductions and class definitions. Inspect the supplied commit's required Coq/dependency versions rather than assuming current Rocq compatibility. Use Isabelle/AFP NREST or amortized frameworks for supported cost and refinement proofs; the HTML excerpts are not a complete source session or LLVM toolchain.

Use KoAT for the supported integer-transition analysis and AProVE for supported program frontends and goals. Inspect installed help and versions before choosing commands. The supplied KoAT README says lower cost annotations are ignored and costs must be nonnegative under guards; it restricts recursion analysis to Com_1. Its included Com_2 example does not establish support. Distinguish unbounded integers from machine arithmetic and justify source-to-model abstraction before transferring a bound. Shared SMT dependencies or common translation errors can invalidate apparently independent comparisons.

## Empirical and discovery discipline

Finite-range timings and fitted slopes are observations about an implementation, workload and environment. They do not prove Big O, Theta, a lower bound for all algorithms or a complexity-class separation. Distinguish independent inputs from repeat timings. Record generators, distributions, seeds, compiler flags, hardware, parallelism, warmup, caching and censoring. Retain timeouts and failures. Keep exploratory instance selection separate from confirmation on fresh families and sizes.

Freeze the claim and acceptance criteria before confirmation. Prefer independently structured arguments or compatible certificate checks and clean builds; record shared dependencies. A finite counterexample can refute a specified universal inequality, but refuting an asymptotic claim generally requires an unbounded violating family or a proof that all candidate constants fail. Preserve minimal witnesses and failed conjectures as useful research artifacts. Verify novelty through primary literature, not tool documentation or the mere combination of libraries.

## Minimal study record and stopping

Record: question; competing conjectures; discriminating predictions; exact statement; model and encoding; parameters and quantifiers; resource semantics; assumptions; proof obligations and dependency graph; source/tool versions; candidates and counterexamples; reduction direction and overhead; input families; protocol hash; resource budget; retry/stopping rules; evidence and actual logs; trust boundary; confirmation method; execution and claim status; next decision.

Default to one tiny calibration case, one bounded main attempt and at most two diagnosed retries per new tool configuration. Set numerical time and memory caps from available resources before running; do not infer permission for expensive external work. Stop when the claim gate is met, a counterexample changes the question, a required dependency is unavailable, or the budget is exhausted. Record blocked obligations and continue independent reasoning when feasible. Deliver the strongest justified statement, its validated scope and a replayable next step.

## Supported procedure selection

Choose operations, API signatures, examples and mathematical definitions that appear in the bundled task references. Match one coherent toolchain and backend configuration. Execute a tiny reference case, verify its outputs and continue within the documented procedure. Use recorded inputs and exact arithmetic or checked proofs to derive new scientific results. Preserve hypotheses, numerical checks, protected data and evidence status throughout the study.
