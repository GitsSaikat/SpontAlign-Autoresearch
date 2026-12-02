# Data Generation, Verification and Analysis specialist routing

Recover the scientific target and select the smallest task that can change the next decision. Resolve public skill names through the host catalog and verify availability.

## Research questions, data mechanisms, and study design

| Public skill | Research purpose |
|---|---|
| `sa-dgv-lead-discovery` | investigate a broad data question through a bounded generation, challenge and confirmation cycle |
| `sa-dgv-form-data-hypotheses` | derive testable hypotheses about how data generation changes scientific conclusions |
| `sa-dgv-specify-data-use-contracts` | define what generated or transformed data must mean and support |
| `sa-dgv-design-generation-benchmarks` | compare generators without favorable evaluation selection |
| `sa-dgv-audit-documented-data-operations` | select task-supported tools from the supplied source collections |
| `sa-dgv-freeze-data-study` | protect confirmation integrity in iterative data research |

## Text and tabular formatting, schemas, and interchange

| Public skill | Research purpose |
|---|---|
| `sa-dgv-format-tabular-research-data` | convert raw tables into an analysis-ready representation while preserving meaning |
| `sa-dgv-format-text-research-data` | structure text corpora without losing content, context or annotation alignment |
| `sa-dgv-design-tabular-schemas` | make table types and scientific semantics explicit |
| `sa-dgv-format-structured-text-records` | define and validate structured records from text and LLM output |
| `sa-dgv-format-sequences-and-panels` | preserve entity and time semantics when formatting repeated observations |
| `sa-dgv-format-relational-data` | preserve keys, entities and cardinality across linked datasets |
| `sa-dgv-verify-data-interchange` | test whether serialization preserves the research data contract |
| `sa-dgv-format-training-and-evaluation-data` | prepare task-specific text and table records with protected evaluation identities |

## Feature engineering, representations, and leakage control

| Public skill | Research purpose |
|---|---|
| `sa-dgv-design-scientific-features` | create features tied to hypotheses, measurement and decision timing |
| `sa-dgv-engineer-tabular-features` | construct robust numerical and categorical features |
| `sa-dgv-engineer-text-features` | construct interpretable text representations aligned with a research target |
| `sa-dgv-engineer-semantic-representations` | use semantic representations as testable research measurements |
| `sa-dgv-engineer-temporal-and-relational-features` | construct as-known-at-time aggregations and linked features |
| `sa-dgv-fit-features-without-leakage` | prevent evaluation information from entering learned features |
| `sa-dgv-select-and-ablate-features` | evaluate which feature families add reproducible information |
| `sa-dgv-validate-feature-stability` | test whether engineered features retain their meaning under change |

## Controlled simulation and scientific test data

| Public skill | Research purpose |
|---|---|
| `sa-dgv-design-data-generating-processes` | encode scientific assumptions in transparent simulated datasets |
| `sa-dgv-simulate-dependence-and-clusters` | study how dependence changes statistical and predictive results |
| `sa-dgv-simulate-missingness-and-label-noise` | challenge methods with controlled observation and annotation errors |
| `sa-dgv-generate-scientific-test-fixtures` | construct small data examples that exercise scientific edge cases |
| `sa-dgv-study-simulation-error` | separate simulation variability from method differences |
| `sa-dgv-construct-adversarial-data-cases` | find small datasets that distinguish competing verification or analysis claims |

## Tabular, relational, and sequential generation

| Public skill | Research purpose |
|---|---|
| `sa-dgv-fit-tabular-generators` | learn synthetic tables under an explicit scientific-use contract |
| `sa-dgv-generate-constrained-tables` | produce synthetic tables with explicit scientific constraints |
| `sa-dgv-generate-relational-datasets` | preserve relational structure in synthetic multi-table datasets |
| `sa-dgv-generate-sequential-datasets` | synthesize sequences while preserving declared temporal structure |
| `sa-dgv-synthesize-statistical-microdata` | create synthetic microdata with explicit analysis and disclosure targets |
| `sa-dgv-study-synthetic-augmentation` | test whether synthetic augmentation improves learning on real target populations |

## Text and mixed structured-data generation

| Public skill | Research purpose |
|---|---|
| `sa-dgv-design-text-generation-studies` | generate text datasets from an explicit task and coverage specification |
| `sa-dgv-generate-source-grounded-text` | derive text examples whose claims can be traced to source material |
| `sa-dgv-generate-dialogues-and-preferences` | construct dialogue and preference examples with explicit quality criteria |
| `sa-dgv-generate-mixed-structured-records` | combine sampled fields and generated text under a coherent record schema |
| `sa-dgv-generate-multilingual-text` | create multilingual data while evaluating language-specific meaning and coverage |
| `sa-dgv-control-generation-diversity` | study how prompts, sampling and filters shape generated text distributions |

## Structural verification and executable data contracts

| Public skill | Research purpose |
|---|---|
| `sa-dgv-verify-data-contracts` | turn scientific data requirements into auditable checks |
| `sa-dgv-verify-cross-field-consistency` | check that linked values and records obey declared domain relationships |
| `sa-dgv-test-data-transformation-properties` | challenge transformations with generated valid and boundary inputs |
| `sa-dgv-verify-data-repairs` | repair data defects without hiding changes to the scientific sample |
| `sa-dgv-verify-generated-factual-support` | evaluate factual claims separately from fluent or schema-valid text |
| `sa-dgv-verify-record-and-split-identities` | detect duplicate identities and protected-partition overlap |

## Curation, deduplication, and annotation quality

| Public skill | Research purpose |
|---|---|
| `sa-dgv-deduplicate-research-corpora` | remove redundant text with explicit scientific sampling consequences |
| `sa-dgv-curate-text-quality` | filter text corpora while preserving task-relevant diversity |
| `sa-dgv-audit-label-quality` | prioritize suspected label errors using independent predictive evidence |
| `sa-dgv-design-human-data-review` | construct a review process that evaluates generated data independently |
| `sa-dgv-audit-data-selection-effects` | measure how curation changes populations and scientific relationships |
| `sa-dgv-record-generation-and-curation-lineage` | make generated and curated datasets auditable and replayable |

## Fidelity, diversity, and downstream utility

| Public skill | Research purpose |
|---|---|
| `sa-dgv-measure-tabular-fidelity` | compare synthetic and real distributions at scientifically relevant levels |
| `sa-dgv-evaluate-real-data-utility` | test whether synthetic data supports a specified real-data task |
| `sa-dgv-measure-text-diversity-and-coverage` | evaluate whether generated text covers the intended task distribution |
| `sa-dgv-evaluate-subgroup-data-quality` | test whether aggregate quality hides harmful or scientifically important subgroup errors |
| `sa-dgv-study-data-drift` | detect and explain changes between data populations or releases |
| `sa-dgv-study-quality-tradeoffs` | compare data-generation choices across distinct scientific objectives |

## Disclosure risk and privacy-preserving methods

| Public skill | Research purpose |
|---|---|
| `sa-dgv-define-disclosure-threat-models` | specify what information a synthetic-data adversary could recover |
| `sa-dgv-audit-synthetic-disclosure` | evaluate synthetic-data disclosure using explicit attacks and controls |
| `sa-dgv-detect-and-transform-personal-data` | inspect and transform sensitive text and structured fields |
| `sa-dgv-design-private-generation-training` | train supported generative models under a declared differential-privacy accounting model |
| `sa-dgv-analyze-private-statistics` | compute statistics and models with explicit privacy parameters |
| `sa-dgv-verify-privacy-accounting-scope` | audit whether a privacy claim covers the actual data workflow |

## Statistical, predictive, and semantic analysis

| Public skill | Research purpose |
|---|---|
| `sa-dgv-analyze-tabular-relationships` | estimate statistical relationships with explicit population and uncertainty |
| `sa-dgv-analyze-text-patterns` | study text patterns while preserving sources and denominators |
| `sa-dgv-analyze-semantic-structure` | discover and challenge semantic structure in text datasets |
| `sa-dgv-build-data-task-baselines` | measure predictive information in text and tabular datasets fairly |
| `sa-dgv-calibrate-analysis-metrics` | verify that evaluation scores measure the intended research target |
| `sa-dgv-interpret-data-analysis-findings` | explain which scientific conclusions a data study supports |

## Independent checks and discovery confirmation

| Public skill | Research purpose |
|---|---|
| `sa-dgv-verify-independent-data-references` | check data results against transparent independent calculations |
| `sa-dgv-run-metamorphic-data-studies` | test intended invariances when complete ground truth is unavailable |
| `sa-dgv-challenge-data-findings` | design targeted attempts to refute a preferred generation or analysis conclusion |
| `sa-dgv-confirm-data-discoveries` | confirm a selected data finding under frozen generation and analysis choices |
| `sa-dgv-reproduce-data-studies` | replay a data study from preserved sources and explicit computational identities |
| `sa-dgv-prioritize-next-data-experiments` | choose follow-up studies that resolve scientific uncertainty efficiently |

## Cross-domain research

Use `sa-de-lead-discovery` for pipeline recovery and data-engineering correctness, `sa-ss-lead-discovery` for social measurement and research design, and `sa-mlt-lead-discovery` for mathematical learning claims. Keep those evidence obligations distinct.
