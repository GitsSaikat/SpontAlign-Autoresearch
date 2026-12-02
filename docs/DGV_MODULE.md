# Data Generation, Verification and Analysis

76 scientific workflows across 12 categories. Start with `sa-dgv-lead-discovery` and a broad question. The agent constructs competing explanations, designs meaningful data contracts, generates discriminating cases, verifies transformations, evaluates real-data utility and privacy, and confirms findings independently. Eight dedicated formatting workflows and eight feature-engineering workflows support text and tabular research.

## Research questions, data mechanisms, and study design

| Skill | Research purpose |
|---|---|
| [sa-dgv-lead-discovery](../095-dgv-research-design/sa-dgv-lead-discovery/SKILL.md) | investigate a broad data question through a bounded generation, challenge and confirmation cycle |
| [sa-dgv-form-data-hypotheses](../095-dgv-research-design/sa-dgv-form-data-hypotheses/SKILL.md) | derive testable hypotheses about how data generation changes scientific conclusions |
| [sa-dgv-specify-data-use-contracts](../095-dgv-research-design/sa-dgv-specify-data-use-contracts/SKILL.md) | define what generated or transformed data must mean and support |
| [sa-dgv-design-generation-benchmarks](../095-dgv-research-design/sa-dgv-design-generation-benchmarks/SKILL.md) | compare generators without favorable evaluation selection |
| [sa-dgv-audit-documented-data-operations](../095-dgv-research-design/sa-dgv-audit-documented-data-operations/SKILL.md) | select task-supported tools from the supplied source collections |
| [sa-dgv-freeze-data-study](../095-dgv-research-design/sa-dgv-freeze-data-study/SKILL.md) | protect confirmation integrity in iterative data research |

## Text and tabular formatting, schemas, and interchange

| Skill | Research purpose |
|---|---|
| [sa-dgv-format-tabular-research-data](../096-dgv-data-formatting/sa-dgv-format-tabular-research-data/SKILL.md) | convert raw tables into an analysis-ready representation while preserving meaning |
| [sa-dgv-format-text-research-data](../096-dgv-data-formatting/sa-dgv-format-text-research-data/SKILL.md) | structure text corpora without losing content, context or annotation alignment |
| [sa-dgv-design-tabular-schemas](../096-dgv-data-formatting/sa-dgv-design-tabular-schemas/SKILL.md) | make table types and scientific semantics explicit |
| [sa-dgv-format-structured-text-records](../096-dgv-data-formatting/sa-dgv-format-structured-text-records/SKILL.md) | define and validate structured records from text and LLM output |
| [sa-dgv-format-sequences-and-panels](../096-dgv-data-formatting/sa-dgv-format-sequences-and-panels/SKILL.md) | preserve entity and time semantics when formatting repeated observations |
| [sa-dgv-format-relational-data](../096-dgv-data-formatting/sa-dgv-format-relational-data/SKILL.md) | preserve keys, entities and cardinality across linked datasets |
| [sa-dgv-verify-data-interchange](../096-dgv-data-formatting/sa-dgv-verify-data-interchange/SKILL.md) | test whether serialization preserves the research data contract |
| [sa-dgv-format-training-and-evaluation-data](../096-dgv-data-formatting/sa-dgv-format-training-and-evaluation-data/SKILL.md) | prepare task-specific text and table records with protected evaluation identities |

## Feature engineering, representations, and leakage control

| Skill | Research purpose |
|---|---|
| [sa-dgv-design-scientific-features](../097-dgv-feature-engineering/sa-dgv-design-scientific-features/SKILL.md) | create features tied to hypotheses, measurement and decision timing |
| [sa-dgv-engineer-tabular-features](../097-dgv-feature-engineering/sa-dgv-engineer-tabular-features/SKILL.md) | construct robust numerical and categorical features |
| [sa-dgv-engineer-text-features](../097-dgv-feature-engineering/sa-dgv-engineer-text-features/SKILL.md) | construct interpretable text representations aligned with a research target |
| [sa-dgv-engineer-semantic-representations](../097-dgv-feature-engineering/sa-dgv-engineer-semantic-representations/SKILL.md) | use semantic representations as testable research measurements |
| [sa-dgv-engineer-temporal-and-relational-features](../097-dgv-feature-engineering/sa-dgv-engineer-temporal-and-relational-features/SKILL.md) | construct as-known-at-time aggregations and linked features |
| [sa-dgv-fit-features-without-leakage](../097-dgv-feature-engineering/sa-dgv-fit-features-without-leakage/SKILL.md) | prevent evaluation information from entering learned features |
| [sa-dgv-select-and-ablate-features](../097-dgv-feature-engineering/sa-dgv-select-and-ablate-features/SKILL.md) | evaluate which feature families add reproducible information |
| [sa-dgv-validate-feature-stability](../097-dgv-feature-engineering/sa-dgv-validate-feature-stability/SKILL.md) | test whether engineered features retain their meaning under change |

## Controlled simulation and scientific test data

| Skill | Research purpose |
|---|---|
| [sa-dgv-design-data-generating-processes](../098-dgv-controlled-simulation/sa-dgv-design-data-generating-processes/SKILL.md) | encode scientific assumptions in transparent simulated datasets |
| [sa-dgv-simulate-dependence-and-clusters](../098-dgv-controlled-simulation/sa-dgv-simulate-dependence-and-clusters/SKILL.md) | study how dependence changes statistical and predictive results |
| [sa-dgv-simulate-missingness-and-label-noise](../098-dgv-controlled-simulation/sa-dgv-simulate-missingness-and-label-noise/SKILL.md) | challenge methods with controlled observation and annotation errors |
| [sa-dgv-generate-scientific-test-fixtures](../098-dgv-controlled-simulation/sa-dgv-generate-scientific-test-fixtures/SKILL.md) | construct small data examples that exercise scientific edge cases |
| [sa-dgv-study-simulation-error](../098-dgv-controlled-simulation/sa-dgv-study-simulation-error/SKILL.md) | separate simulation variability from method differences |
| [sa-dgv-construct-adversarial-data-cases](../098-dgv-controlled-simulation/sa-dgv-construct-adversarial-data-cases/SKILL.md) | find small datasets that distinguish competing verification or analysis claims |

## Tabular, relational, and sequential generation

| Skill | Research purpose |
|---|---|
| [sa-dgv-fit-tabular-generators](../099-dgv-tabular-generation/sa-dgv-fit-tabular-generators/SKILL.md) | learn synthetic tables under an explicit scientific-use contract |
| [sa-dgv-generate-constrained-tables](../099-dgv-tabular-generation/sa-dgv-generate-constrained-tables/SKILL.md) | produce synthetic tables with explicit scientific constraints |
| [sa-dgv-generate-relational-datasets](../099-dgv-tabular-generation/sa-dgv-generate-relational-datasets/SKILL.md) | preserve relational structure in synthetic multi-table datasets |
| [sa-dgv-generate-sequential-datasets](../099-dgv-tabular-generation/sa-dgv-generate-sequential-datasets/SKILL.md) | synthesize sequences while preserving declared temporal structure |
| [sa-dgv-synthesize-statistical-microdata](../099-dgv-tabular-generation/sa-dgv-synthesize-statistical-microdata/SKILL.md) | create synthetic microdata with explicit analysis and disclosure targets |
| [sa-dgv-study-synthetic-augmentation](../099-dgv-tabular-generation/sa-dgv-study-synthetic-augmentation/SKILL.md) | test whether synthetic augmentation improves learning on real target populations |

## Text and mixed structured-data generation

| Skill | Research purpose |
|---|---|
| [sa-dgv-design-text-generation-studies](../100-dgv-text-generation/sa-dgv-design-text-generation-studies/SKILL.md) | generate text datasets from an explicit task and coverage specification |
| [sa-dgv-generate-source-grounded-text](../100-dgv-text-generation/sa-dgv-generate-source-grounded-text/SKILL.md) | derive text examples whose claims can be traced to source material |
| [sa-dgv-generate-dialogues-and-preferences](../100-dgv-text-generation/sa-dgv-generate-dialogues-and-preferences/SKILL.md) | construct dialogue and preference examples with explicit quality criteria |
| [sa-dgv-generate-mixed-structured-records](../100-dgv-text-generation/sa-dgv-generate-mixed-structured-records/SKILL.md) | combine sampled fields and generated text under a coherent record schema |
| [sa-dgv-generate-multilingual-text](../100-dgv-text-generation/sa-dgv-generate-multilingual-text/SKILL.md) | create multilingual data while evaluating language-specific meaning and coverage |
| [sa-dgv-control-generation-diversity](../100-dgv-text-generation/sa-dgv-control-generation-diversity/SKILL.md) | study how prompts, sampling and filters shape generated text distributions |

## Structural verification and executable data contracts

| Skill | Research purpose |
|---|---|
| [sa-dgv-verify-data-contracts](../101-dgv-structural-verification/sa-dgv-verify-data-contracts/SKILL.md) | turn scientific data requirements into auditable checks |
| [sa-dgv-verify-cross-field-consistency](../101-dgv-structural-verification/sa-dgv-verify-cross-field-consistency/SKILL.md) | check that linked values and records obey declared domain relationships |
| [sa-dgv-test-data-transformation-properties](../101-dgv-structural-verification/sa-dgv-test-data-transformation-properties/SKILL.md) | challenge transformations with generated valid and boundary inputs |
| [sa-dgv-verify-data-repairs](../101-dgv-structural-verification/sa-dgv-verify-data-repairs/SKILL.md) | repair data defects without hiding changes to the scientific sample |
| [sa-dgv-verify-generated-factual-support](../101-dgv-structural-verification/sa-dgv-verify-generated-factual-support/SKILL.md) | evaluate factual claims separately from fluent or schema-valid text |
| [sa-dgv-verify-record-and-split-identities](../101-dgv-structural-verification/sa-dgv-verify-record-and-split-identities/SKILL.md) | detect duplicate identities and protected-partition overlap |

## Curation, deduplication, and annotation quality

| Skill | Research purpose |
|---|---|
| [sa-dgv-deduplicate-research-corpora](../102-dgv-curation-annotation/sa-dgv-deduplicate-research-corpora/SKILL.md) | remove redundant text with explicit scientific sampling consequences |
| [sa-dgv-curate-text-quality](../102-dgv-curation-annotation/sa-dgv-curate-text-quality/SKILL.md) | filter text corpora while preserving task-relevant diversity |
| [sa-dgv-audit-label-quality](../102-dgv-curation-annotation/sa-dgv-audit-label-quality/SKILL.md) | prioritize suspected label errors using independent predictive evidence |
| [sa-dgv-design-human-data-review](../102-dgv-curation-annotation/sa-dgv-design-human-data-review/SKILL.md) | construct a review process that evaluates generated data independently |
| [sa-dgv-audit-data-selection-effects](../102-dgv-curation-annotation/sa-dgv-audit-data-selection-effects/SKILL.md) | measure how curation changes populations and scientific relationships |
| [sa-dgv-record-generation-and-curation-lineage](../102-dgv-curation-annotation/sa-dgv-record-generation-and-curation-lineage/SKILL.md) | make generated and curated datasets auditable and replayable |

## Fidelity, diversity, and downstream utility

| Skill | Research purpose |
|---|---|
| [sa-dgv-measure-tabular-fidelity](../103-dgv-quality-utility/sa-dgv-measure-tabular-fidelity/SKILL.md) | compare synthetic and real distributions at scientifically relevant levels |
| [sa-dgv-evaluate-real-data-utility](../103-dgv-quality-utility/sa-dgv-evaluate-real-data-utility/SKILL.md) | test whether synthetic data supports a specified real-data task |
| [sa-dgv-measure-text-diversity-and-coverage](../103-dgv-quality-utility/sa-dgv-measure-text-diversity-and-coverage/SKILL.md) | evaluate whether generated text covers the intended task distribution |
| [sa-dgv-evaluate-subgroup-data-quality](../103-dgv-quality-utility/sa-dgv-evaluate-subgroup-data-quality/SKILL.md) | test whether aggregate quality hides harmful or scientifically important subgroup errors |
| [sa-dgv-study-data-drift](../103-dgv-quality-utility/sa-dgv-study-data-drift/SKILL.md) | detect and explain changes between data populations or releases |
| [sa-dgv-study-quality-tradeoffs](../103-dgv-quality-utility/sa-dgv-study-quality-tradeoffs/SKILL.md) | compare data-generation choices across distinct scientific objectives |

## Disclosure risk and privacy-preserving methods

| Skill | Research purpose |
|---|---|
| [sa-dgv-define-disclosure-threat-models](../104-dgv-privacy/sa-dgv-define-disclosure-threat-models/SKILL.md) | specify what information a synthetic-data adversary could recover |
| [sa-dgv-audit-synthetic-disclosure](../104-dgv-privacy/sa-dgv-audit-synthetic-disclosure/SKILL.md) | evaluate synthetic-data disclosure using explicit attacks and controls |
| [sa-dgv-detect-and-transform-personal-data](../104-dgv-privacy/sa-dgv-detect-and-transform-personal-data/SKILL.md) | inspect and transform sensitive text and structured fields |
| [sa-dgv-design-private-generation-training](../104-dgv-privacy/sa-dgv-design-private-generation-training/SKILL.md) | train supported generative models under a declared differential-privacy accounting model |
| [sa-dgv-analyze-private-statistics](../104-dgv-privacy/sa-dgv-analyze-private-statistics/SKILL.md) | compute statistics and models with explicit privacy parameters |
| [sa-dgv-verify-privacy-accounting-scope](../104-dgv-privacy/sa-dgv-verify-privacy-accounting-scope/SKILL.md) | audit whether a privacy claim covers the actual data workflow |

## Statistical, predictive, and semantic analysis

| Skill | Research purpose |
|---|---|
| [sa-dgv-analyze-tabular-relationships](../105-dgv-analysis/sa-dgv-analyze-tabular-relationships/SKILL.md) | estimate statistical relationships with explicit population and uncertainty |
| [sa-dgv-analyze-text-patterns](../105-dgv-analysis/sa-dgv-analyze-text-patterns/SKILL.md) | study text patterns while preserving sources and denominators |
| [sa-dgv-analyze-semantic-structure](../105-dgv-analysis/sa-dgv-analyze-semantic-structure/SKILL.md) | discover and challenge semantic structure in text datasets |
| [sa-dgv-build-data-task-baselines](../105-dgv-analysis/sa-dgv-build-data-task-baselines/SKILL.md) | measure predictive information in text and tabular datasets fairly |
| [sa-dgv-calibrate-analysis-metrics](../105-dgv-analysis/sa-dgv-calibrate-analysis-metrics/SKILL.md) | verify that evaluation scores measure the intended research target |
| [sa-dgv-interpret-data-analysis-findings](../105-dgv-analysis/sa-dgv-interpret-data-analysis-findings/SKILL.md) | explain which scientific conclusions a data study supports |

## Independent checks and discovery confirmation

| Skill | Research purpose |
|---|---|
| [sa-dgv-verify-independent-data-references](../106-dgv-validation-discovery/sa-dgv-verify-independent-data-references/SKILL.md) | check data results against transparent independent calculations |
| [sa-dgv-run-metamorphic-data-studies](../106-dgv-validation-discovery/sa-dgv-run-metamorphic-data-studies/SKILL.md) | test intended invariances when complete ground truth is unavailable |
| [sa-dgv-challenge-data-findings](../106-dgv-validation-discovery/sa-dgv-challenge-data-findings/SKILL.md) | design targeted attempts to refute a preferred generation or analysis conclusion |
| [sa-dgv-confirm-data-discoveries](../106-dgv-validation-discovery/sa-dgv-confirm-data-discoveries/SKILL.md) | confirm a selected data finding under frozen generation and analysis choices |
| [sa-dgv-reproduce-data-studies](../106-dgv-validation-discovery/sa-dgv-reproduce-data-studies/SKILL.md) | replay a data study from preserved sources and explicit computational identities |
| [sa-dgv-prioritize-next-data-experiments](../106-dgv-validation-discovery/sa-dgv-prioritize-next-data-experiments/SKILL.md) | choose follow-up studies that resolve scientific uncertainty efficiently |

## Minimal researcher instructions

“Investigate whether synthetic records improve rare-group prediction on real held-out entities. Preserve formatting, feature and privacy lineage, challenge leakage explanations, and confirm under frozen choices.”

“Prepare these multilingual documents and linked tables for research. Preserve IDs, units, missing codes and text offsets; engineer features available at prediction time and verify every conversion on small cases.”

Read [the scientific contract](DGV_SCIENTIFIC_CONTRACT.md) and the [source provenance manifest](../sources/data-generation-verification-analysis/manifest.json). All 76 workflows, routing, contracts, templates, and upstream provenance pointers are self-contained inside their skill folders (discoverable via [components.json](../components.json)) without redistributing third-party documentation archives.
