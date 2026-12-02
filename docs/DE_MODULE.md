# SpontAlign-Autoresearch — data engineering

60 scientific workflows in 10 categories. Start with `sa-de-lead-discovery`. Select documented procedures, establish scientific assumptions, execute a tiny reference case, and continue toward the recorded research question.

# SpontAlign-Autoresearch task routing

Choose the smallest documented scientific task and resolve its public skill name through the catalog.

## Research questions, data strategy, and study design

| Skill | Scientific procedure |
|---|---|
| `sa-de-lead-discovery` | carry a data-engineering research question through a bounded hypothesis, construction, challenge, and confirmation cycle |
| `sa-de-form-data-hypotheses` | turn a data anomaly or pipeline observation into competing falsifiable explanations |
| `sa-de-specify-data-contracts` | define a dataset in terms that preserve scientific meaning across tools and runs |
| `sa-de-audit-source-coverage` | select data-engineering operations from the supplied source inventory |
| `sa-de-lock-data-study` | prespecify data and systems comparisons so exploratory choices do not contaminate confirmation |
| `sa-de-select-minimal-data-stack` | choose data tools according to semantics scale and operational requirements |

## Source acquisition and incremental ingestion

| Skill | Scientific procedure |
|---|---|
| `sa-de-profile-source-interfaces` | establish reliable source semantics before extracting research data |
| `sa-de-ingest-paginated-apis` | extract API records without silent omissions duplication or unbounded retries |
| `sa-de-design-incremental-loads` | advance source watermarks only when durable target state supports safe replay |
| `sa-de-extract-consistent-databases` | obtain a research extract whose cross-table consistency is justified |
| `sa-de-ingest-files-and-objects` | acquire file datasets with explicit completeness version and storage assumptions |
| `sa-de-reconcile-source-changes` | keep research datasets consistent with source updates while preserving historical reproducibility |

## Schemas, identity, time, and data semantics

| Skill | Scientific procedure |
|---|---|
| `sa-de-design-identity-and-grain` | prevent scientific distortion from ambiguous keys or mixed observational units |
| `sa-de-validate-types-and-nulls` | preserve the distinction between missing invalid and meaningful values across data systems |
| `sa-de-normalize-time-semantics` | make event time availability time and time zones explicit in research datasets |
| `sa-de-harmonize-units-and-categories` | combine sources without confusing numerically compatible but semantically different measurements |
| `sa-de-manage-schema-evolution` | change dataset structure without silently breaking consumers or scientific definitions |
| `sa-de-prevent-research-data-leakage` | construct features cohorts and splits using only information permitted at each research decision |

## Transformations, SQL, and analytical models

| Skill | Scientific procedure |
|---|---|
| `sa-de-build-dataframe-transformations` | implement research transformations with explicit invariants and backend behavior |
| `sa-de-audit-join-cardinality` | prevent unintended multiplication or exclusion of research observations |
| `sa-de-design-sql-analytical-models` | build modular analytical tables whose grain lineage and tests preserve the research question |
| `sa-de-validate-sql-dialect-transfers` | translate SQL while preserving null time type and aggregation semantics |
| `sa-de-build-incremental-models` | maintain derived tables correctly under new late corrected and deleted source records |
| `sa-de-validate-aggregations-and-windows` | derive aggregates and windowed features with correct denominators boundaries and weighting |

## Storage, table evolution, and reproducible snapshots

| Skill | Scientific procedure |
|---|---|
| `sa-de-design-columnar-layouts` | choose file partition and row-group structure using measured workload requirements |
| `sa-de-freeze-research-snapshots` | create identifiable dataset versions that can be replayed without consulting mutable latest state |
| `sa-de-manage-iceberg-tables` | use supported Iceberg catalog and snapshot operations without assuming cross-engine compatibility |
| `sa-de-manage-delta-tables` | apply supported Delta table operations with explicit version retention and concurrency semantics |
| `sa-de-publish-datasets-atomically` | avoid exposing partial multi-file outputs or advancing state before publication succeeds |
| `sa-de-study-retention-and-replay` | preserve the data and metadata needed to reproduce research under evolving storage |

## Orchestration, backfills, and failure recovery

| Skill | Scientific procedure |
|---|---|
| `sa-de-design-recoverable-workflows` | orchestrate pipeline dependencies with explicit materialization and recovery contracts |
| `sa-de-make-tasks-replay-safe` | ensure retries and repeated runs do not duplicate lose or silently change research records |
| `sa-de-plan-partitions-and-backfills` | recompute affected data without corrupting current outputs or leaking future information |
| `sa-de-manage-pipeline-state` | make persistent workflow state auditable recoverable and consistent with durable outputs |
| `sa-de-coordinate-transactions-and-concurrency` | prevent races lost updates and inconsistent publication across pipeline workers |
| `sa-de-recover-failed-data-runs` | diagnose a failed pipeline and resume without hiding partial or invalid outcomes |

## Distributed execution and performance studies

| Skill | Scientific procedure |
|---|---|
| `sa-de-choose-execution-strategy` | select an execution model using workload semantics and measured resource limits |
| `sa-de-analyze-query-plans` | identify expensive data operations without changing their scientific semantics |
| `sa-de-control-partitions-and-skew` | diagnose uneven work and expensive shuffles with an explicit equivalence check |
| `sa-de-control-memory-and-spill` | derive and test a resource plan for large data transformations |
| `sa-de-benchmark-data-systems` | compare data engines or pipeline designs under controlled reproducible conditions |
| `sa-de-study-data-system-scalability` | identify scaling limits and mechanisms using controlled size and concurrency experiments |

## Streaming, event time, and delivery semantics

| Skill | Scientific procedure |
|---|---|
| `sa-de-specify-event-streams` | define event identity ordering and update semantics before implementing streaming research pipelines |
| `sa-de-design-event-time-windows` | compute windowed results with explicit lateness and completeness assumptions |
| `sa-de-manage-kafka-offsets` | consume events with a source-to-sink checkpoint policy that supports safe replay |
| `sa-de-design-stateful-streaming` | maintain bounded correct per-key state under event replay and expiration |
| `sa-de-verify-delivery-semantics` | determine which exactly-once at-least-once or at-most-once claims the whole pipeline supports |
| `sa-de-reconcile-batch-and-stream` | compare bounded-reference and streaming outputs under aligned event-time and update semantics |

## Data quality, lineage, and evidence integrity

| Skill | Scientific procedure |
|---|---|
| `sa-de-design-data-quality-checks` | translate scientific assumptions into meaningful data validation gates |
| `sa-de-audit-missingness-and-selection` | determine how ingestion validation and filtering change the represented research population |
| `sa-de-detect-data-contract-drift` | distinguish source semantic changes from expected variation and pipeline faults |
| `sa-de-record-research-lineage` | connect every research dataset and result to actual source transformation and run identities |
| `sa-de-audit-dataset-provenance` | establish where research data came from and which versions can actually be reproduced |
| `sa-de-validate-privacy-and-access-boundaries` | keep research pipelines within authorized source destination and disclosure scope |

## Independent validation and discovery synthesis

| Skill | Scientific procedure |
|---|---|
| `sa-de-verify-independent-data-references` | check scientific transformations through a small implementation with different failure modes |
| `sa-de-run-metamorphic-data-tests` | validate invariants when exact large-output answers are unavailable |
| `sa-de-inject-data-pipeline-failures` | test recovery and completeness claims through isolated reproducible faults |
| `sa-de-reproduce-data-studies` | reconstruct a published or prior pipeline result before extending its conclusions |
| `sa-de-confirm-data-discoveries` | challenge selected data or systems findings using frozen contracts and fresh evidence |
| `sa-de-synthesize-data-discoveries` | turn successful failed and inconclusive pipeline work into defensible knowledge and next questions |

## Scientific execution

Read [DE scientific contract](DE_SCIENTIFIC_CONTRACT.md). Use the bundled source definitions and operations, keep evidence linked to the actual run, and preserve study inputs and proof hypotheses.
