# Research data engineering scientific contract

## Autonomous research cycle

Recover the existing scientific aim, data/pipeline state, protected artifacts, prior failures and accepted decisions. Infer routine defaults and continue reversible authorized work; request only indispensable missing intent, access or authorization. A broad question is sufficient to start a bounded investigation. Use this workflow for valid research datasets and reproducible data-system studies across scientific domains.

Define competing explanations, including source incompleteness, wrong identity/grain, temporal leakage, schema/unit mismatch, stale state, join expansion, numerical differences and a genuine scientific or systems mechanism. Choose a small separating study, lock contracts and comparisons, build a readable independent reference, execute within budget, attempt counterexamples and controlled failures, confirm independently and report the strongest justified finding. A minimized defect, corrected cohort definition or failed completeness assumption can be the useful result.

Start with one tiny calibration case and one bounded main attempt, with at most two diagnosed retries for a new configuration by default. Declare numerical time, memory, storage, concurrency and retry caps before execution. Stop at a claim gate, decisive counterexample, unavailable indispensable dependency or exhausted budget. Continue independent scientific reasoning when an integration is blocked; record unexecuted work accurately.

## Scientific meaning and data integrity

Define the research population/estimand, unit of observation, entity/event/version identity, record grain, eligibility and measurement provenance. Specify field meanings, units, domains, null/NaN/sentinel distinctions, type/precision, timezone and interval boundaries. Separate event, ingestion, publication, correction and decision times. Availability governs what a learner or historical decision can know; event-time ordering alone does not prevent leakage.

Preserve raw sources, prior versions and protected TRAIN/validation/TEST rules. Fit data-derived transformations only on authorized partitions. Track every ingestion failure, quarantine, filter and exclusion into the final cohort. Report selection/missingness validated scope rather than asserting that cleaning removes bias. Hashes establish byte identity, not truth, representativeness, licensing or scientific validity. Use actual evidence for access and redistribution statements; documentation examples grant no authorization.

State join cardinalities, null-key behavior, tie handling, aggregation denominators and weighting. A successful join may multiply observations; equal row counts do not prove equal values or identities. A mean of means requires justified weights. Avoid deleting duplicates without a semantic rule. Record deterministic ordering when relevant and declared tolerances for floating-point operations. SQL translation, dbt compilation, type compatibility and passing schemas do not establish semantic equivalence.

## Incremental, transactional and temporal semantics

Define source change ordering, correction/deletion events, primary keys, cursor tie-breakers and overlap windows. Distinguish observed watermarks from committed checkpoints. For a stable source set ordered by (updated_at, id), keyset traversal uses updated_at > t OR (updated_at = t AND id > k), with matching ORDER BY and durable state. This solves ties in that stable ordering, not late visibility below the cursor or mutable values at the same position. Bound lateness and replay an overlap or use a complete change feed/full reconciliation when necessary. Advance correctness-critical state only after a stage-appropriate commit that supports durable recovery: extraction state may follow a validated immutable raw outbox commit, while sink offsets follow final validated sink publication. Never point a checkpoint at an unavailable batch. Define the observable effect explicitly, distinguishing transport records, physical objects, logical rows and historical completeness. Test equal timestamps, late updates, repeated events, source resets, empty runs, concurrent workers and crash-after-write-before-acknowledgment. A strict timestamp-only greater-than cursor can omit tied records; a replay-safe merge still needs a complete incremental filter.

Specify transaction isolation, source snapshot scope and storage consistency separately. Chunking over several connections does not automatically share one database snapshot. Object listings and multi-file writes are not universally atomic. ETags are not universal content checksums. Publish validated immutable versions through supported commit/manifest/catalog boundaries; do not assume directory rename semantics on object storage. An in-process lock does not coordinate separate hosts. Scope concurrency and exactly-once claims to the complete source/processor/sink/side-effect failure model.

Historical backfills must distinguish as-known-at-time data from present-day corrected truth. Recompute all affected windows/partitions, not only the newest partition. Preserve snapshot dependencies, including raw objects, schemas, code/config and catalog metadata. Never run destructive vacuum, garbage collection, retention expiry or overwrite protected datasets without explicit authorization. Plan and simulate such changes on disposable copies; do not classify artifacts as unnecessary from filename or size.

## Streaming and distributed execution

Define event identity, partition/key ordering, serialization, corrections, event time and processing time. Watermarks are progress estimates under source/runner assumptions, not proof that no earlier event can arrive. State window closure, allowed lateness, triggers, accumulation/retraction and provisional/final output semantics. State TTL changes deduplication/completeness guarantees. Test out-of-order, duplicate, dropped, corrected and expired events on a bounded replay.

Verify Kafka offset and sink commit order. Early commits can lose effects; late commits can replay them. Producer idempotence and one engine's exactly-once processing do not automatically cover unrelated external writes. A local runner test does not certify a production runner, catalog or connector. Record capabilities of the installed implementation and mark unsupported stages blocked.

Choose a minimal stack based on semantics and measured resource requirements. Input size alone does not bound peak memory; joins, grouping, caching, skew and collecting results locally can dominate. Lazy execution and streaming capabilities are operator/version-specific. Measure shuffle, spill, tail partitions and state growth. Do not infer asymptotic complexity or general engine superiority from a fitted slope or one cached query.

## Validity, performance and evidence

Pass output-equivalence and scientific-contract gates before performance comparisons. Fix source versions, workload families, result definitions, baseline tuning, cache/compile/startup boundaries, hardware and concurrency. Use independent workloads/partitions rather than repeated timings alone. Retain failed, censored, OOM and timed-out runs and report uncertainty appropriate to the independent unit. Reserve fresh confirmation workloads after exploratory selection. Record shared engines, solvers, source abstractions and libraries that limit independence.

Distinguish authored procedures, source inspection, structural checks, exact tiny-reference checks, API smoke tests, genuine external integration, production deployment and independent scientific confirmation. Scheduler success, an emitted lineage event or a passing schema is not certification of the dataset or research conclusion. Source documentation does not imply installed software. Never claim tools ran, datasets were reconstructed, novel mechanisms found or systems improved without actual evidence.

Use controlled failure injection only in isolated disposable fixtures unless explicit authorization covers live systems. Preserve failure schedules and durable state. Derive metamorphic properties from actual semantics; floating-point sums are not exactly associative and legitimate corrections need not preserve old values. Validate witnesses and minimize divergences before changing a scientific claim.

## Documented operations and environments

Use Polars/pandas for supported transformations, Arrow/Parquet for schemas and interchange, SQLAlchemy for database contracts, dlt for supported extraction/loading, fsspec for backend-specific file access, dbt for analytical models, one appropriate orchestrator, Pandera/GX for checks, Spark/Dask for justified distribution, Beam/Kafka for supported event semantics, Iceberg/Delta for supported table guarantees, OpenLineage for recorded provenance and SQLGlot for scoped SQL analysis. Inspect installed APIs, optional drivers, native dependencies, table protocols and backend capabilities before execution.

Resolve specialists by public name through the host catalog; do not assume sibling bundles are installed. Reuse existing ML/AI theory specialists for statistical assumptions and formal theorems, and computational-complexity specialists for asymptotic machine/resource claims. If unavailable, record the gap and continue feasible work under this contract without inventing an invocation.

## Minimal handoff

Record: scientific question and competing hypotheses; estimand/cohort/unit; source and output snapshot IDs; semantic/schema/time contracts; change/commit/checkpoint semantics; transformations and dependency graph; tool/backend versions; quality/exclusion rules; protected splits; workload/independent units; protocol hash and budgets; all attempts, failures and actual logs; independent references; evidence and claim status; confirmation method; limits and next decision. Deliver a replayable next step needing only indispensable researcher choices.

## Supported procedure selection

Choose operations, API signatures, examples and mathematical definitions that appear in the bundled task references. Match one coherent toolchain and backend configuration. Execute a tiny reference case, verify its outputs and continue within the documented procedure. Use recorded inputs and exact arithmetic or checked proofs to derive new scientific results. Preserve hypotheses, numerical checks, protected data and evidence status throughout the study.
