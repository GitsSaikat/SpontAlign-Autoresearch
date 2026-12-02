# Welcome to SpontAlign-Autoresearch

SpontAlign-Autoresearch is organized into **20 standalone components** ([components.json](components.json)). Choose only the component(s) needed for your research area — for example, QML research uses `qml` (`sa-qml-lead-discovery`) on its own without installing `core-ml`.

For AI agents installing or using the library, read [docs/AGENT_INSTALL.md](docs/AGENT_INSTALL.md) first:
- Discover units: `node packages/spontalign-autoresearch/bin/cli.js components --json` or `recommend "<topic>" --json`
- Install only what you need: `node packages/spontalign-autoresearch/bin/cli.js install --components <id> --local --agents <agent>`
- **If installation fails:** every `<category>/<skill-name>/` folder is self-contained. Read, copy, or scrape the needed `SKILL.md` and local `references/`, `templates/`, and `scripts/` directly without running the installer.

Inspect [README.md](README.md) and [docs/SKILL_INDEX.md](docs/SKILL_INDEX.md). Choose a skill by its trigger and read only relevant references. For a cross-disciplinary or core ML project, start with `sa-lead-research`. Loading it does not schedule recurring work.

## Quantum Machine Learning (QML)

Start with `sa-qml-lead-discovery` or select `--components qml` and read [the QML module](docs/QML_MODULE.md).

## Quantum Error Correction (QEC)

Start with `sa-qec-lead-discovery` or select `--components qec` and read [the QEC module](docs/QEC_MODULE.md).

## Quantum Key Distribution (QKD)

Start with `sa-qkd-lead-discovery` or select `--components qkd` and read [the QKD module](docs/QKD_MODULE.md).

## Quantum Hardware Architectures (QHA)

Start with `sa-qha-lead-discovery` or select `--components qha` and read [the QHA module](docs/QHA_MODULE.md).

## Computational Complexity (CC)

Start with `sa-cc-lead-discovery` or select `--components cc` and read [the CC module](docs/CC_MODULE.md).

## Machine Learning & AI Theory (MLT)

Start with `sa-mlt-lead-discovery` or select `--components mlt` and read [the MLT module](docs/MLT_MODULE.md).

## Research Data Engineering (DE)

Start with `sa-de-lead-discovery` or select `--components de` and read [the DE module](docs/DE_MODULE.md).

## AI for Social Science

The [AI for Social Science module](docs/SS_MODULE.md) adds 76 workflows across 12 categories, including eight questionnaire and instrument design skills. Start with `sa-ss-lead-discovery`. Prior skills and aliases remain valid.

## Data Generation, Verification and Analysis

The [module](docs/DGV_MODULE.md) adds 76 scientific workflows across 12 categories, including eight data-formatting and eight feature-engineering workflows. Start with `sa-dgv-lead-discovery`. All prior skill documents and selectors remain unchanged.

## Economics

Start with `sa-econ-lead-discovery` and read [the Economics module](docs/ECON_MODULE.md). Use `sa-econ-generate-research-ideas` for new questions and `sa-econ-develop-economic-policy` for financed, distribution-aware options.

## Finance

Start with `sa-fin-lead-discovery` and read [the Finance module](docs/FIN_MODULE.md). Use `sa-fin-generate-research-ideas` for questions and `sa-fin-develop-financial-policy` for institution- and welfare-oriented policy options.

## Physics

Start with `sa-phy-lead-discovery` and read [the Physics module](docs/PHY_MODULE.md). Use `sa-phy-generate-research-ideas` for testable questions.

## Biology

Start with `sa-bio-lead-discovery` and read [the Biology module](docs/BIO_MODULE.md). Use `sa-bio-generate-research-ideas` for testable questions and `sa-bio-design-next-biological-experiments` for discriminating follow-up.

## Chemistry

Start with `sa-chem-lead-discovery` and read [the Chemistry module](docs/CHEM_MODULE.md). Use `sa-chem-generate-research-ideas` for testable questions and `sa-chem-design-orthogonal-chemical-validation` for independent evidence design.

## ML and GPU research

Start with `sa-develop-cuda-python-kernels` or select `--components ml-gpu` and read [the ML/GPU module](docs/ML_GPU_MODULE.md).

## Agents, security, and predictive research

Start with `sa-build-typed-research-agents` or select `--components agent-security` and read [the Agent & Security module](docs/AGENT_SECURITY_MODULE.md).

## Journal manuscript writing

Start with `sa-plan-journal-manuscripts` or select `--components journal-writing` and read [the Journal Manuscript Writing module](docs/JOURNAL_WRITING_MODULE.md).

## Simulated peer review

Start with `sa-simulate-peer-review` or select `--components peer-review` and read [the Simulated Peer Review module](docs/PEER_REVIEW_MODULE.md).

## Photonics, optics, and electromagnetism

Start with `sa-poem-lead-optical-research` or select `--components photonics` and read [the Photonics module](docs/PHOTONICS_MODULE.md).

