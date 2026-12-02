![SpontAlign AutoResearch](assets/spontalign-autoresearch-banner.gif)

# SpontAlign-Autoresearch

**Research Spontaneously**

**A scientific research assistant for AI agents.**

Bring SpontAlign-Autoresearch a research question, a preliminary result, or a manuscript. It helps you turn that starting point into a study, choose methods that fit the question, and judge how far the evidence supports your conclusion. It supports computational, experimental, observational, qualitative, theoretical, and synthesis work.

Brought to you by **GitsSaikat** (SpontAlign ❤️).

[How it works](#how-it-works) · [For AI agents](#for-ai-agents) · [Quick start](#quick-start) · [Research areas](#research-areas) · [Category directory](#category-directory) · [Validation](#validation) · [Contributing and citation](#contributing-and-citation)

## How it works

| Research stage | What the assistant helps you do |
|---|---|
| Frame the question | Identify what is known, propose competing explanations, and decide what observation could distinguish them. |
| Design the study | Choose the simplest credible baseline, define controls and outcomes, and set a budget and an independent check. |
| Run and verify | Check documented interfaces and start with a small reference case. Run the analyses or simulations your environment supports and record the inputs, settings, and outputs. |
| Interpret the evidence | Compare results against the alternatives, examine uncertainty and adverse findings, and choose the next test that could change the conclusion. |
| Write and review | Trace claims to results, adapt the manuscript to the target journal, and rehearse reviewer feedback. |

The assistant uses discipline-specific skills and source references to work through these stages. Its research record distinguishes proposed work, completed checks, and independent confirmation. [Research contract](docs/RESEARCH_CONTRACT.md)

## For AI agents

> **Agent installation policy:** Every domain in SpontAlign-Autoresearch is a **standalone unit** ([components.json](components.json) · [Agent installation guide](docs/AGENT_INSTALL.md)).
> 1. **Install only what the task requires.** If the user is doing Quantum Machine Learning research, install only `--components qml` (`35` skills) — you do **not** need `core-ml` (`144` skills) or `--all` (`1,077` skills). Combine units only when needed (for example `--components qml,journal-writing`).
> 2. **Inspect components first.** Run `components --json` or `recommend "<topic>" --json` (or read `components.json`) to choose the smallest matching component, category, or skill.
> 3. **If installation fails, use the library manually without installing.** Every `<category>/<skill-name>/` directory is self-contained (`SKILL.md`, `references/`, `templates/`, `scripts/`). On any installer, environment, integrity, permission, or host-layout failure, do **not** block the user's research: read, copy (`cp -r`), or fetch/scrape only the needed skill folder(s) directly using [components.json](components.json) and [catalog.json](catalog.json).

## Quick start

Use **Node.js 18+**. Clone the repository and run these commands from its root. The installer uses the local catalog and has no npm dependencies.

```bash
git clone https://github.com/GitsSaikat/SpontAlign-AutoResearch.git
cd SpontAlign-AutoResearch
```

**1. Discover standalone components and pick only what you need.**

```bash
node packages/spontalign-autoresearch/bin/cli.js components
node packages/spontalign-autoresearch/bin/cli.js recommend "quantum machine learning barren plateau"
```

**2. Preview and install a standalone component (for example, QML without ML skills).**

```bash
node packages/spontalign-autoresearch/bin/cli.js install \
  --components qml --local --agents claude --dry-run

node packages/spontalign-autoresearch/bin/cli.js install \
  --components qml --local --agents claude
```

**3. Or install a single skill into a dedicated review folder.**

```bash
node packages/spontalign-autoresearch/bin/cli.js install \
  --skills sa-lead-research --target ../research-skills
```

**4. Start a study with the assistant.**

> My new method beats the baseline on one dataset. Help me decide whether the gain comes from the method or the evaluation setup. Propose a comparison that separates those explanations, tell me what evidence you need, and record what would change the conclusion.

Use `sa-lead-research` for general or ML studies, or the standalone domain entry skill (such as `sa-qml-lead-discovery` for QML or `sa-poem-lead-optical-research` for photonics).

Each installed bundle includes its own resources. Use the [agent installation guide](docs/AGENT_INSTALL.md) or [installation guide](docs/INSTALLATION.md) to select a component, choose a host layout, or import skills through your host’s skill manager. The local installer refuses to overwrite unowned or modified copies and removes only its own unmodified bundles.

**If installation fails (zero-install / manual use):** You do not need the installer to use any part of this library. Look up your domain in [components.json](components.json), open its entry `SKILL.md` (for example `023-qml-research-design/sa-qml-lead-discovery/SKILL.md`) along with its local `references/`, `templates/`, and `scripts/`, or copy/scrape only the skill folders you need directly into your agent's skills folder. See [docs/AGENT_INSTALL.md](docs/AGENT_INSTALL.md#step-3-manual-zero-install-fallback-if-installation-fails).

<details>
<summary>Combine components, install by category, update, or uninstall</summary>

Combine two standalone components (for example QML + journal writing) or preview a single category:

```bash
node packages/spontalign-autoresearch/bin/cli.js install \
  --components qml,journal-writing --local --agents codex --dry-run

node packages/spontalign-autoresearch/bin/cli.js install \
  --categories 011-evaluation --local --agents codex --dry-run
```

Update or remove previously installed bundles (these match the Quick start installs above):

```bash
node packages/spontalign-autoresearch/bin/cli.js update \
  --target ../research-skills
node packages/spontalign-autoresearch/bin/cli.js uninstall \
  --skills sa-lead-research --target ../research-skills
node packages/spontalign-autoresearch/bin/cli.js uninstall \
  --components qml --local --agents claude
```

`update` and `uninstall` only act on bundles this installer placed in that destination; selecting a skill that was never installed there stops the operation before any change.

</details>

## Research areas

Choose a standalone component based on the question you want to answer or the evidence you need to check. The module guides explain their scientific scope and starting workflows. [Agent installation guide](docs/AGENT_INSTALL.md) · [Component manifest](components.json) · [Skill index](docs/SKILL_INDEX.md) · [Machine-readable catalog](catalog.json)

| Area | Modules | What to use them for |
|---|---|---|
| Quantum research | [Machine learning](docs/QML_MODULE.md), [error correction](docs/QEC_MODULE.md), [key distribution](docs/QKD_MODULE.md), [hardware architectures](docs/QHA_MODULE.md) | Design model comparisons, test decoders and protocol assumptions, and connect circuit, field, and device models. |
| Theory and computation | [Computational complexity](docs/CC_MODULE.md), [ML/AI theory](docs/MLT_MODULE.md), [ML/GPU methods](docs/ML_GPU_MODULE.md) | Develop conjectures and proofs, check reductions, and benchmark kernels and models. |
| Data and agents | [Research data engineering](docs/DE_MODULE.md), [data generation and verification](docs/DGV_MODULE.md), [agents, security, and predictive research](docs/AGENT_SECURITY_MODULE.md) | Build traceable data pipelines, audit features and outputs, and evaluate research agents. |
| Social science and policy | [AI for social science](docs/SS_MODULE.md), [economics](docs/ECON_MODULE.md), [finance](docs/FIN_MODULE.md) | Design questionnaires, develop research questions, and assess welfare, institutions, and financial policy. |
| Physical and life sciences | [Physics](docs/PHY_MODULE.md), [biology](docs/BIO_MODULE.md), [chemistry](docs/CHEM_MODULE.md), [photonics, optics, and electromagnetism](docs/PHOTONICS_MODULE.md) | Compare models with measurements, design studies, and verify computational results against reference cases. |
| Manuscripts and review | [Journal manuscript writing](docs/JOURNAL_WRITING_MODULE.md), [simulated peer review](docs/PEER_REVIEW_MODULE.md) | Apply journal requirements, tie manuscript claims to results, and rehearse reviewer and editor feedback. |

## Sources and reproducibility

The `sources/` directory holds upstream provenance metadata, version/commit pins, license links, and section indexes (not verbatim third-party documentation mirrors or package archives). The assistant uses these provenance records to locate official upstream documentation, verify installed package interfaces before running them, and record which sources, methods, and settings support each result. [Documented operations](docs/DOCUMENTED_OPERATIONS.md)

When an upstream link has moved, agents recover the current page from the old link (same project only) and record the replacement in `.spontalign-link-updates.json` next to the installed skills, so later runs use it. Maintainers fold collected fixes back into the skill records with `scripts/apply_link_updates.py`. [Source links](docs/SOURCE_LINKS.md)

## Validation

Use **Python 3.10+** for the checks. The validators cover catalog structure, aliases, bundled resources, source fidelity, and release integrity. Installer tests cover selection, updates, and file ownership. Domain execution and scientific confirmation are recorded separately. [Validation guide](docs/VALIDATION.md)

```bash
npm run validate
node --test
python -m unittest discover -s tests -p 'test_*.py'
```

## Contributing and citation

Start with the contributor instructions before adding skills or updating the catalog. Consult the migration guide for legacy names and selectors. [Contributing](CONTRIBUTING.md) · [Migration](docs/MIGRATION.md) · [Changelog](docs/CHANGELOG.md)

Cite **GitsSaikat**, *SpontAlign-Autoresearch*, using the release you worked with. The authored package uses MIT terms. Upstream material carries its own notices and terms. [Citation](CITATION.cff) · [License](LICENSE) · [Notice](NOTICE)

## Category directory

Open a research area to find the category that fits your task. Each category links to its workflows in the repository.

<details>
<summary><strong>Shared research and machine learning</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research coordination](000-autoresearch-skill/) | Plan, lead, pause, and resume research with explicit evidence and stopping criteria. | 4 |
| [Model architecture](001-model-architecture/) | Design and compare model architectures, including Transformer, state-space, recurrent, and graph models. | 8 |
| [Tokenization](002-tokenization/) | Build and evaluate tokenizers for the language and corpus under study. | 4 |
| [Fine-tuning](003-fine-tuning/) | Adapt pretrained models while tracking data, configuration, and evaluation. | 6 |
| [Mechanistic interpretability](004-mechanistic-interpretability/) | Investigate how model features and internal components contribute to behavior. | 6 |
| [Data processing](005-data-processing/) | Curate and transform datasets, then check readiness for training or evaluation. | 4 |
| [Post-training](006-post-training/) | Compare supervised instruction tuning, preference learning, and reinforcement learning for language models. | 10 |
| [Safety and alignment](007-safety-alignment/) | Evaluate safety behavior and apply alignment methods, classifiers, and guardrails. | 9 |
| [Distributed training](008-distributed-training/) | Configure distributed training and check whether changes preserve training behavior. | 8 |
| [Infrastructure](009-infrastructure/) | Plan and run research workloads on suitable compute infrastructure. | 5 |
| [Optimization](010-optimization/) | Study efficiency methods such as attention optimization and model quantization. | 9 |
| [Evaluation](011-evaluation/) | Design evaluations and compare models under a consistent benchmark protocol. | 5 |
| [Inference and serving](012-inference-serving/) | Serve language models and measure inference behavior under defined workloads. | 6 |
| [MLOps](013-mlops/) | Track experiments, artifacts, and model outputs across research runs. | 6 |
| [Agents](014-agents/) | Build research agents and examine how they use tools, state, and feedback. | 11 |
| [RAG](015-rag/) | Build and evaluate retrieval pipelines, embeddings, and grounding. | 7 |
| [Prompt engineering](016-prompt-engineering/) | Develop and evaluate prompts, structured outputs, and constrained generation. | 6 |
| [Observability](017-observability/) | Trace model and agent runs to locate errors and inspect behavior. | 4 |
| [Multimodal](018-multimodal/) | Design and test workflows involving text, images, audio, or other modalities. | 12 |
| [Emerging techniques](019-emerging-techniques/) | Evaluate methods such as model merging, distillation, pruning, and speculative decoding. | 8 |
| [ML paper writing](020-ml-paper-writing/) | Draft ML papers and prepare figures, citations, and reproducible scientific claims. | 6 |
| [Research ideation](021-research-ideation/) | Generate research questions, compare ideas, and turn promising gaps into testable studies. | 4 |
| [Agent-native research artifacts](022-agent-native-research-artifact/) | Package research artifacts for agents and review their rigor and portability. | 5 |

</details>

<details>
<summary><strong>Quantum machine learning</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](023-qml-research-design/) | Design quantum ML studies with explicit hypotheses, protocols, and baselines. | 5 |
| [Data encoding](024-qml-data-encoding/) | Choose and compare representations for encoding classical data in quantum circuits. | 5 |
| [Models](025-qml-models/) | Construct quantum ML models and select architectures suited to the task. | 5 |
| [Optimization and trainability](026-qml-optimization-trainability/) | Analyze optimization, gradient behavior, and trainability in quantum models. | 5 |
| [Execution](027-qml-execution/) | Prepare and run quantum ML workflows with controlled execution settings. | 5 |
| [Noise mitigation](028-qml-noise-mitigation/) | Model noise and evaluate mitigation against appropriate reference conditions. | 5 |
| [Evaluation and discovery](029-qml-evaluation-discovery/) | Evaluate quantum ML findings and plan independent confirmation. | 5 |

</details>

<details>
<summary><strong>Quantum error correction</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](030-qec-research-design/) | Design quantum error correction studies and define comparison conditions. | 5 |
| [Code construction](031-qec-code-construction/) | Construct and inspect quantum error-correcting codes and their structure. | 5 |
| [Fault models](032-qec-fault-models/) | Define fault and noise models for error correction experiments. | 5 |
| [Decoding](033-qec-decoding/) | Select, configure, and evaluate decoders against matched fault conditions. | 6 |
| [Experiment execution](034-qec-experiment-execution/) | Run and record quantum error correction experiments under a fixed protocol. | 4 |
| [Scaling and resources](035-qec-scaling-resources/) | Assess how decoding and logical performance scale with resource use. | 4 |
| [Validation and discovery](036-qec-validation-discovery/) | Validate error correction results and identify unexplained failure modes. | 5 |

</details>

<details>
<summary><strong>Quantum key distribution</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](037-qkd-research-design/) | Plan quantum key distribution studies with explicit trust and evidence assumptions. | 5 |
| [Protocol and channel models](038-qkd-protocol-channel-models/) | Describe QKD protocols, devices, and channel conditions for comparison. | 5 |
| [Security analysis](039-qkd-security-analysis/) | Check QKD security reasoning against the protocol and threat assumptions. | 5 |
| [Finite-key statistics](040-qkd-finite-key-statistics/) | Quantify finite-sample uncertainty and estimate finite-key performance. | 5 |
| [Post-processing](041-qkd-postprocessing/) | Study reconciliation, error handling, and privacy amplification after key exchange measurements. | 5 |
| [Continuous-variable experiments](042-qkd-experimental-cv/) | Design and analyze continuous-variable QKD experiments and calibration checks. | 4 |
| [Networks and systems](043-qkd-network-systems/) | Model QKD networks and examine system-level performance and trade-offs. | 4 |
| [Validation and discovery](044-qkd-validation-discovery/) | Cross-check key-rate and security conclusions against independent evidence. | 5 |

</details>

<details>
<summary><strong>Quantum hardware architectures</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](045-qha-research-design/) | Define testable research questions for quantum devices and architectures. | 5 |
| [Superconducting circuits](046-qha-superconducting-circuits/) | Model superconducting circuits and compare their design and operating parameters. | 5 |
| [Electromagnetic analysis](047-qha-electromagnetic-analysis/) | Analyze electromagnetic fields, modes, and coupling in quantum hardware. | 5 |
| [Layout and fabrication](048-qha-layout-fabrication/) | Plan device layouts and account for fabrication constraints in hardware studies. | 4 |
| [Photonic devices](049-qha-photonic-devices/) | Model photonic components and their role in quantum hardware. | 5 |
| [Semiconductor spin devices](050-qha-semiconductor-spin/) | Study semiconductor quantum devices, spin behavior, and relevant parameters. | 4 |
| [Dynamics and control](051-qha-dynamics-control/) | Model quantum dynamics and assess control protocols and errors. | 4 |
| [Optimization and uncertainty](052-qha-optimization-uncertainty/) | Optimize hardware designs and test sensitivity to uncertain parameters. | 5 |
| [Architecture co-design](053-qha-architecture-codesign/) | Compare architectures by linking device, control, and resource choices. | 4 |
| [Validation and discovery](054-qha-validation-discovery/) | Validate hardware predictions with reference cases and independent evidence. | 5 |

</details>

<details>
<summary><strong>Computational complexity</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](055-cc-research-design/) | Turn a complexity question into a precise problem, conjecture, and evidence plan. | 5 |
| [Cost models](056-cc-cost-models/) | Specify computational models, encodings, and the resources counted in a bound. | 5 |
| [Algorithm bounds](057-cc-algorithm-bounds/) | Analyze algorithms and derive or verify resource bounds. | 5 |
| [Reductions and hardness](058-cc-reductions-hardness/) | Construct reductions and check the assumptions behind hardness arguments. | 5 |
| [Advanced models](059-cc-advanced-models/) | Study problems in specialized computational models and complexity settings. | 5 |
| [Formal verification](060-cc-formal-verification/) | Formalize definitions and check complexity arguments with proof assistants. | 5 |
| [Automated analysis](061-cc-automated-analysis/) | Apply automated tools to analyze computational behavior and bounds. | 5 |
| [Validation and discovery](062-cc-validation-discovery/) | Test conjectures and proofs against boundary cases and counterexamples. | 5 |

</details>

<details>
<summary><strong>Machine learning and AI theory</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](063-mlt-research-design/) | Frame theoretical ML questions and choose a route to prove or refute a claim. | 5 |
| [Mathematical models](064-mlt-mathematical-models/) | Specify mathematical models, assumptions, and objects used in ML theory. | 5 |
| [Statistical learning](065-mlt-statistical-learning/) | Study generalization, learning guarantees, and statistical assumptions. | 5 |
| [Optimization theory](066-mlt-optimization-theory/) | Analyze optimization dynamics, convergence, and learning objectives. | 5 |
| [Stochastic dynamics](067-mlt-stochastic-dynamics/) | Study stochastic learning dynamics and theoretical behavior under randomness. | 5 |
| [Representation theory](068-mlt-representation-theory/) | Analyze what learned representations encode and when they generalize. | 5 |
| [Conjectures and counterexamples](069-mlt-conjectures-counterexamples/) | Form conjectures and search for examples that distinguish or refute them. | 5 |
| [Formal proof engineering](070-mlt-formal-proof-engineering/) | Develop, structure, and check formal proofs for ML theory. | 5 |
| [Computer-assisted analysis](071-mlt-computer-assisted-analysis/) | Use symbolic and numerical checks to explore theoretical claims. | 5 |
| [Validation and discovery](072-mlt-validation-discovery/) | Audit theoretical arguments and identify independent tests of their conclusions. | 5 |

</details>

<details>
<summary><strong>Research data engineering</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](073-de-research-design/) | Design a research data pipeline around the study and its evidence requirements. | 6 |
| [Ingestion](074-de-ingestion/) | Collect and ingest data with explicit source and completeness checks. | 6 |
| [Schemas and data semantics](075-de-schema-semantics/) | Define schemas, data types, and the meaning of fields across sources. | 6 |
| [Transformations](076-de-transformations/) | Implement transformations and verify joins, aggregations, and outputs. | 6 |
| [Storage and snapshots](077-de-storage-snapshots/) | Store and version datasets so a study can recover the data it used. | 6 |
| [Orchestration and recovery](078-de-orchestration-recovery/) | Orchestrate data jobs and verify retry and recovery behavior. | 6 |
| [Distributed performance](079-de-distributed-performance/) | Measure and improve distributed data processing under controlled workloads. | 6 |
| [Streaming](080-de-streaming/) | Process research data streams and handle ordering, time, and state. | 6 |
| [Quality and lineage](081-de-quality-lineage/) | Check data quality and trace records through a pipeline. | 6 |
| [Validation and discovery](082-de-validation-discovery/) | Validate pipeline outputs and isolate discrepancies that could affect results. | 6 |

</details>

<details>
<summary><strong>AI for social science</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](083-ss-research-design/) | Frame social-science questions and choose evidence suited to the research design. | 6 |
| [Questionnaire design](084-ss-questionnaire-design/) | Draft, adapt, pilot, and review questionnaires and measurement instruments. | 8 |
| [Qualitative and mixed methods](085-ss-qualitative-mixed-methods/) | Design qualitative and mixed-methods studies and interpret their evidence. | 6 |
| [Sampling and data](086-ss-sampling-data/) | Define populations, sampling plans, and data collection requirements. | 6 |
| [Measurement](087-ss-measurement/) | Evaluate how well measures reflect the constructs under study. | 6 |
| [Causal and policy evaluation](088-ss-causal-policy-evaluation/) | Assess causal claims and policy effects with assumptions and comparison groups made explicit. | 8 |
| [Statistical models](089-ss-statistical-models/) | Fit and compare statistical models for social-science questions. | 6 |
| [AI-assisted text measurement](090-ss-ai-text-measurement/) | Use AI-assisted text analysis to measure constructs and check validity. | 6 |
| [Spatial and network analysis](091-ss-spatial-networks/) | Analyze spatial patterns and relationships in network data. | 6 |
| [Social policy simulation](092-ss-social-policy-simulation/) | Simulate policy scenarios and test their assumptions and sensitivities. | 6 |
| [Evidence synthesis](093-ss-evidence-synthesis/) | Synthesize evidence across studies and assess differences in context or design. | 6 |
| [Validation and discovery](094-ss-validation-discovery/) | Validate social-science findings and identify follow-up studies. | 6 |

</details>

<details>
<summary><strong>Data generation, verification, and analysis</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](095-dgv-research-design/) | Design a study around the data to generate, inspect, or verify. | 6 |
| [Data formatting](096-dgv-data-formatting/) | Convert, normalize, and validate data formats for downstream analysis. | 8 |
| [Feature engineering](097-dgv-feature-engineering/) | Construct and audit features against the scientific question and evaluation split. | 8 |
| [Controlled simulation](098-dgv-controlled-simulation/) | Generate controlled simulations with known assumptions and reference outcomes. | 6 |
| [Tabular generation](099-dgv-tabular-generation/) | Generate synthetic tabular data and document parameters and constraints. | 6 |
| [Text generation](100-dgv-text-generation/) | Generate text data and verify its labels, constraints, and intended coverage. | 6 |
| [Structural verification](101-dgv-structural-verification/) | Check schemas, relationships, and structural invariants in generated data. | 6 |
| [Curation annotation](102-dgv-curation-annotation/) | Curate records and design annotation and review procedures. | 6 |
| [Data quality and utility](103-dgv-quality-utility/) | Measure data quality and utility for the task it is intended to support. | 6 |
| [Privacy](104-dgv-privacy/) | Assess privacy risks and apply documented data-protection checks. | 6 |
| [Analysis](105-dgv-analysis/) | Analyze tabular relationships and text patterns, compare predictive baselines, and interpret metrics. | 6 |
| [Validation and discovery](106-dgv-validation-discovery/) | Independently verify data-generation claims and downstream findings. | 6 |

</details>

<details>
<summary><strong>Economics</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](107-econ-research-design/) | Form economic questions and choose models or evidence suited to them. | 6 |
| [Data and measurement](108-econ-data-measurement/) | Define economic variables, units, indicators, and source assumptions. | 6 |
| [Econometrics](109-econ-econometrics/) | Estimate economic relationships and diagnose model and inference assumptions. | 6 |
| [Causal policy evaluation](110-econ-causal-policy-evaluation/) | Identify and evaluate causal policy effects with credible comparisons. | 7 |
| [Forecasting](111-econ-forecasting/) | Build economic forecasts and compare them with reference models. | 5 |
| [Macroeconomic and structural models](112-econ-macro-structural/) | Study macroeconomic and structural models under stated assumptions. | 6 |
| [Industrial organization](113-econ-industrial-organization/) | Analyze markets, firms, prices, and competitive behavior. | 5 |
| [Fiscal policy and distribution](114-econ-fiscal-distribution/) | Study fiscal policy and how its effects vary across groups. | 5 |
| [Spatial and environmental economics](115-econ-spatial-environment/) | Analyze geographic and environmental dimensions of economic outcomes. | 4 |
| [Optimization and equilibrium](116-econ-optimization-equilibrium/) | Formulate and solve economic optimization and equilibrium problems. | 4 |
| [Policy development](117-econ-policy-development/) | Develop policy options and compare welfare and distributional consequences. | 7 |
| [Validation and discovery](118-econ-validation-discovery/) | Challenge economic findings with sensitivity checks and independent evidence. | 5 |

</details>

<details>
<summary><strong>Finance</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](119-fin-research-design/) | Design finance studies with clear hypotheses, baselines, and decision criteria. | 6 |
| [Data and measurement](120-fin-data-measurement/) | Define financial data, return conventions, measurement timing, and quality checks. | 6 |
| [Pricing and risk](121-fin-pricing-risk/) | Study asset or derivative pricing and quantify financial risk. | 6 |
| [Portfolio allocation](122-fin-portfolio-allocation/) | Compare portfolio allocation choices under risk and practical constraints. | 5 |
| [Empirical finance](123-fin-empirical-finance/) | Test empirical finance claims with suitable models and controls. | 6 |
| [Strategy execution](124-fin-strategy-execution/) | Evaluate trading strategies with execution assumptions and cost checks. | 6 |
| [Credit and consumer finance](125-fin-credit-consumers/) | Analyze credit risk and financial outcomes for consumers. | 5 |
| [Insurance risk](126-fin-insurance-risk/) | Model insurance losses, exposure, and risk. | 5 |
| [Systemic risk and institutions](127-fin-systemic-institutions/) | Study financial institutions, dependencies, and systemic risk. | 5 |
| [Climate and transition finance](128-fin-climate-transition/) | Analyze financial exposure to climate scenarios and transition risks. | 5 |
| [Financial policy](129-fin-financial-policy/) | Compare financial policy options, their evidence, and institutional consequences. | 8 |
| [Validation and discovery](130-fin-validation-discovery/) | Check finance conclusions for sensitivity, leakage, and independent support. | 5 |

</details>

<details>
<summary><strong>Physics</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](131-phy-research-design/) | Frame physics hypotheses and design a discriminating calculation or experiment. | 6 |
| [Mathematical models](132-phy-mathematical-models/) | Formulate mathematical models with units, symmetries, and assumptions. | 6 |
| [Numerical methods](133-phy-numerical-methods/) | Choose numerical methods and check accuracy, stability, and convergence. | 6 |
| [Continuum physics and PDEs](134-phy-continuum-pde/) | Study continuum models and PDE solutions with appropriate boundaries. | 6 |
| [Electromagnetics](135-phy-electromagnetics/) | Model electromagnetic fields and check their numerical and physical behavior. | 5 |
| [Materials and atomistics](136-phy-materials-atomistics/) | Study material properties with atomistic and computational models. | 6 |
| [Quantum physics](137-phy-quantum-physics/) | Set up and validate quantum systems and simulations in physics. | 6 |
| [Fluids and transport](138-phy-fluids-transport/) | Model fluid motion and transport and check predictions against reference cases. | 5 |
| [Particles and detectors](139-phy-particles-detectors/) | Analyze particle and detector models and connect them to observables. | 5 |
| [Astrophysics and plasma physics](140-phy-astro-plasma/) | Study astrophysical and plasma phenomena with suitable models and data. | 7 |
| [Experimental inference](141-phy-experimental-inference/) | Infer physical quantities from measurements and propagate uncertainty. | 6 |
| [Validation and discovery](142-phy-validation-discovery/) | Test physical explanations against independent checks and reference limits. | 6 |

</details>

<details>
<summary><strong>Biology</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](143-bio-research-design/) | Frame biology questions and choose observations that distinguish explanations. | 6 |
| [Experimental design](144-bio-experimental-design/) | Design biological experiments with controls, replication, and defined outcomes. | 6 |
| [Sequence analysis and genomics](145-bio-sequence-genomics/) | Analyze biological sequence and genomic data with suitable quality checks. | 5 |
| [Bulk omics](146-bio-bulk-omics/) | Analyze bulk omics data and account for study design and technical variation. | 6 |
| [Single-cell analysis](147-bio-single-cell/) | Analyze single-cell data while checking preprocessing, cell states, and reproducibility. | 7 |
| [Spatial and perturbation data](148-bio-spatial-perturbation/) | Interpret spatial and perturbation data with appropriate controls. | 6 |
| [Microbiome](149-bio-microbiome/) | Study microbiome composition and account for measurement and analysis assumptions. | 5 |
| [Imaging](150-bio-imaging/) | Measure biological features from images and check the analysis against references. | 5 |
| [Molecular biophysics](151-bio-molecular-biophysics/) | Study molecular structure, interactions, and biophysical measurements. | 6 |
| [Proteomics](152-bio-proteomics/) | Analyze proteomics measurements and assess identification and quantification evidence. | 5 |
| [Systems biology](153-bio-systems-biology/) | Model biological systems and test which mechanisms explain observed behavior. | 6 |
| [Evolution](154-bio-evolution/) | Analyze evolutionary relationships and compare evolutionary hypotheses. | 6 |
| [Validation and discovery](155-bio-validation-discovery/) | Check biological interpretations with alternative analyses and independent evidence. | 7 |

</details>

<details>
<summary><strong>Chemistry</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](156-chem-research-design/) | Frame scientific questions in chemistry and design tests for competing explanations. | 6 |
| [Chemical identity and data](157-chem-identity-data/) | Standardize chemical identities, units, and data conventions before comparison. | 6 |
| [Quantum chemistry](158-chem-quantum-chemistry/) | Model electronic structure and compare quantum chemistry methods and results. | 8 |
| [Atomistic dynamics](159-chem-atomistic-dynamics/) | Set up atomistic simulations and assess sampling and model assumptions. | 6 |
| [Free energy](160-chem-free-energy/) | Estimate free-energy differences and check uncertainty and reference consistency. | 5 |
| [Thermodynamics](161-chem-thermodynamics/) | Analyze thermodynamic quantities, states, and consistency relations. | 6 |
| [Kinetics and mechanisms](162-chem-kinetics-mechanisms/) | Compare kinetic models and test candidate reaction mechanisms. | 6 |
| [Materials chemistry](163-chem-materials-chemistry/) | Study chemical materials and evaluate structure–property relationships. | 6 |
| [Analytical chemistry](164-chem-analytical-chemistry/) | Plan analytical measurements and infer chemical quantities from the resulting evidence. | 6 |
| [Electrochemistry](165-chem-electrochemistry/) | Analyze electrochemical systems, measurements, and governing assumptions. | 5 |
| [Machine learning for chemistry](166-chem-chemical-learning/) | Train and evaluate predictive models on chemical representations and data. | 5 |
| [Validation and discovery](167-chem-validation-discovery/) | Check chemical findings against controls, reference results, and independent evidence. | 6 |

</details>

<details>
<summary><strong>ML and GPU research</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [GPU kernels](168-ml-gpu-kernels/) | Develop GPU kernels, accelerate array computations, and prepare models for optimized inference. | 5 |
| [Tabular and time-series modeling](169-ml-tabular-time-series/) | Compare tabular and time-series methods and study imbalance, streaming learners, and anomaly alerts. | 6 |
| [Vision processing](170-ml-vision-processing/) | Process image data and evaluate computer vision workflows. | 3 |
| [Language modeling](171-ml-language-modeling/) | Extract linguistic evidence and study semantic structure in text corpora. | 2 |
| [Control and reinforcement learning](172-ml-control-learning/) | Study learning-based controllers and assess their behavior across conditions. | 4 |
| [Probabilistic design](173-ml-probabilistic-design/) | Use probabilistic models to guide research design and assess uncertainty. | 5 |

</details>

<details>
<summary><strong>Manuscript writing and peer review</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Journal manuscript writing](174-journal-manuscript-writing/) | Prepare journal-specific manuscript sections with claims linked to evidence. | 15 |
| [Simulated peer review](175-simulated-peer-review/) | Simulate reviewer, author, and editor workflows to rehearse peer review. | 14 |

</details>

<details>
<summary><strong>Photonics, optics, and electromagnetism</strong></summary>

| Category | What it helps you do | Skills |
|---|---|---:|
| [Research design](176-poem-research-design/) | Frame optical research questions and design tests of competing explanations. | 6 |
| [Materials and conventions](177-poem-materials-conventions/) | Specify optical material properties, units, and field conventions. | 6 |
| [Electromagnetic devices](178-poem-electromagnetic-devices/) | Simulate electromagnetic devices and verify fields, modes, and numerical settings. | 8 |
| [Photonic chips](179-poem-photonic-chips/) | Design and compare photonic chip layouts, components, and circuit models. | 7 |
| [Imaging and wavefronts](180-poem-imaging-wavefronts/) | Analyze imaging systems, wavefronts, and optical reconstruction. | 7 |
| [Scattering and polarization](181-poem-scattering-polarization/) | Study scattering and polarization using explicit field and measurement conventions. | 6 |
| [Fibers and nonlinear optics](182-poem-fibers-nonlinear-optics/) | Model fibers and nonlinear optical effects under controlled conditions. | 6 |
| [Quantum optics](183-poem-quantum-optics/) | Model optical quantum states and circuits, then test loss, distinguishability, and numerical cutoffs. | 6 |
| [Measurement automation](184-poem-measurement-automation/) | Plan, calibrate, and document optical laboratory measurements. | 6 |
| [Validation and discovery](185-poem-validation-discovery/) | Cross-check optical conclusions against reference cases and independent evidence. | 6 |

</details>

**Total skills: 1,077 across 186 categories.**