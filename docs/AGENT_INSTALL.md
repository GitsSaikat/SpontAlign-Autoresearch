# Agent Installation and Modular Usage Guide

SpontAlign-Autoresearch is organized into **20 standalone components** (`1,077` skills across `186` categories). Every component and every individual skill folder is self-contained.

Follow these three rules when installing or using this library as an AI agent:

1. **Install only what the task requires.** Each domain component works as an independent unit. For example, if the user is doing Quantum Machine Learning research, install only `qml` (`35` skills) — you do **not** need `core-ml` (`144` skills) or other research areas. Do **not** run `--all` unless the user explicitly asks for the entire library.
2. **Choose scope progressively:** pick a single `--components <id>` unit (or combine 2 units, e.g., `--components qml,journal-writing`), narrow to `--categories <cat>` when only one stage is needed, or pick specific `--skills <name>` for a focused task.
3. **If installation fails, use the library manually without installing.** Never block the user's research because of an installer, environment, integrity, permission, or host-layout failure. Read, copy, or scrape the needed `<category>/<skill-name>/` files directly.

---

## Step 1: Discover and select components

Read [components.json](../components.json) directly or query the local CLI (Node.js 18+, zero npm dependencies):

```bash
# List all 20 standalone components with selection guidance (machine-readable)
node packages/spontalign-autoresearch/bin/cli.js components --json

# Match a user's research topic to the minimal component(s) and entry skill(s)
node packages/spontalign-autoresearch/bin/cli.js recommend "quantum circuit barren plateau mitigation" --json

# Preview skills inside one component before installing
node packages/spontalign-autoresearch/bin/cli.js list --components qml --json
```

### Standalone component directory

| Component ID | Aliases | Skills | Entry skill | Guide | When to choose this unit |
|---|---|---:|---|---|---|
| `core-ml` | `core`, `ml`, `shared-ml` | 144 | `sa-lead-research` | [Research contract](RESEARCH_CONTRACT.md) | Core ML/LLM engineering (architectures, tokenization, fine-tuning, interpretability, alignment, RAG, serving, multimodal) or cross-domain coordination. **Skip if only working in a standalone domain below.** |
| `qml` | `quantum-machine-learning` | 35 | `sa-qml-lead-discovery` | [QML guide](QML_MODULE.md) | Quantum ML: encodings, variational circuits, quantum kernels, barren plateaus, shot noise, error mitigation. |
| `qec` | `quantum-error-correction` | 34 | `sa-qec-lead-discovery` | [QEC guide](QEC_MODULE.md) | Quantum error correction: stabilizer/LDPC codes, fault models, decoders, thresholds, resource scaling. |
| `qkd` | `quantum-key-distribution` | 38 | `sa-qkd-lead-discovery` | [QKD guide](QKD_MODULE.md) | QKD protocols, channel/device models, security proofs, finite-key statistics, post-processing, networks. |
| `qha` | `quantum-hardware-architectures` | 46 | `sa-qha-lead-discovery` | [QHA guide](QHA_MODULE.md) | Quantum hardware: superconducting circuits, EM/EPR, layout, photonic/spin devices, control, co-design. |
| `cc` | `computational-complexity` | 40 | `sa-cc-lead-discovery` | [CC guide](CC_MODULE.md) | Complexity theory: cost models, algorithm bounds, reductions, formal proof assistants, automated analysis. |
| `mlt` | `ml-ai-theory`, `ml-theory` | 50 | `sa-mlt-lead-discovery` | [MLT guide](MLT_MODULE.md) | ML/AI theory: statistical learning, optimization/stochastic dynamics, representations, formal proofs. |
| `de` | `data-engineering` | 60 | `sa-de-lead-discovery` | [DE guide](DE_MODULE.md) | Research data engineering: ingestion, schemas, transformations, snapshots, orchestration, streaming, lineage. |
| `ss` | `ai-social-science`, `social-science` | 76 | `sa-ss-lead-discovery` | [SS guide](SS_MODULE.md) | Social science: questionnaires/surveys, qualitative/mixed methods, sampling, causal/policy evaluation, text measurement. |
| `dgv` | `data-generation-verification-analysis` | 76 | `sa-dgv-lead-discovery` | [DGV guide](DGV_MODULE.md) | Synthetic data generation, formatting, leakage-free feature engineering, verification, utility, privacy. |
| `econ` | `economics` | 66 | `sa-econ-lead-discovery` | [Econ guide](ECON_MODULE.md) | Economics: econometrics, causal policy evaluation, macro/structural models, IO, forecasting, fiscal policy. |
| `fin` | `finance` | 68 | `sa-fin-lead-discovery` | [Fin guide](FIN_MODULE.md) | Finance: pricing/risk, portfolio allocation, empirical finance, execution, credit, insurance, systemic/climate risk. |
| `phy` | `physics` | 70 | `sa-phy-lead-discovery` | [Phy guide](PHY_MODULE.md) | Physics: mathematical models, numerical PDEs, EM, materials/atomistics, quantum, fluids, particles, astro/plasma. |
| `bio` | `biology` | 76 | `sa-bio-lead-discovery` | [Bio guide](BIO_MODULE.md) | Biology: experimental units, genomics, bulk/single-cell/spatial omics, microbiome, imaging, proteomics, evolution. |
| `chem` | `chemistry` | 71 | `sa-chem-lead-discovery` | [Chem guide](CHEM_MODULE.md) | Chemistry: chemical identity, quantum chemistry, atomistic dynamics, free energy, thermodynamics, kinetics, electrochemistry. |
| `ml-gpu` | `gpu`, `mlgpu` | 20 | `sa-develop-cuda-python-kernels` | [ML/GPU guide](ML_GPU_MODULE.md) | GPU kernels (CUDA/CuPy/Numba/OpenVINO), tabular/time-series, vision, RL control, Bayesian/probabilistic design. |
| `agent-security` | `agents-security`, `security` | 14 | `sa-build-typed-research-agents` | [Agent/Security guide](AGENT_SECURITY_MODULE.md) | Durable/typed research agents, red-teaming/security, conformal prediction, streaming/anomaly alerts. |
| `journal-writing` | `manuscripts`, `writing` | 15 | `sa-plan-journal-manuscripts` | [Journal guide](JOURNAL_WRITING_MODULE.md) | Journal manuscript drafting, target-journal verification, claim-to-evidence ledgers, figures, revisions. |
| `peer-review` | `review`, `simulated-peer-review` | 14 | `sa-simulate-peer-review` | [Peer review guide](PEER_REVIEW_MODULE.md) | Simulated editorial desk check, isolated multi-reviewer panels, referee reports, rebuttal audits. |
| `photonics` | `poem`, `optics` | 64 | `sa-poem-lead-optical-research` | [Photonics guide](PHOTONICS_MODULE.md) | Photonics, optics, EM devices, photonic chips, wavefronts/imaging, scattering/polarization, fibers, quantum optics. |

> **Tip:** You can combine standalone components when a task spans two needs — for example `--components qml,journal-writing` for a QML study plus manuscript drafting, or `--components bio,peer-review` for a biology study plus simulated review.

---

## Step 2: Install only the selected unit(s)

Preview first with `--dry-run`, then install into the user's target agent layout (`claude`, `cursor`, `codex`, `gemini`, `qwen`, `opencode`, `openclaw`, `agents`, `hermes`, `qoder`) or a custom `--target` folder:

```bash
# Example: QML research only (35 skills — no core-ml skills installed)
node packages/spontalign-autoresearch/bin/cli.js install \
  --components qml --local --agents claude --dry-run

node packages/spontalign-autoresearch/bin/cli.js install \
  --components qml --local --agents claude

# Example: combine a domain with manuscript writing
node packages/spontalign-autoresearch/bin/cli.js install \
  --components photonics,journal-writing --local --agents codex

# Example: narrow to a single category or a single skill
node packages/spontalign-autoresearch/bin/cli.js install \
  --categories 026-qml-optimization-trainability --local --agents cursor
node packages/spontalign-autoresearch/bin/cli.js install \
  --skills sa-qml-lead-discovery --target ../research-skills
```

Alias flags `--modules` and `--domains` work identically to `--components`.

---

## Step 3: Manual zero-install fallback if installation fails

Installation can fail if Node.js 18+ is unavailable, the checkout is incomplete or read-only, an integrity/ownership check blocks writing, the user has only raw web access to the repository, or the host uses a custom skill layout.

**When installation fails, tell the user briefly what failed and immediately proceed using the library manually.** Every skill directory (`<category>/<skill-name>/`) is self-contained and works without running the installer:

```text
<category>/<skill-name>/
├── SKILL.md                  # Actionable workflow, checks, failure handling, deliverable
├── agents/openai.yaml        # Display metadata and prompt metadata
├── references/               # Bundled scientific contract, documented scope, upstream provenance pointers
├── templates/                # Study records, ledgers, model templates (when applicable)
└── scripts/                  # Standalone standard-library verification helpers (when applicable)
```

### Option A — Read skills directly in place (zero copy, zero install)
1. Open [components.json](../components.json) to find the component's `entry_path`, `guide`, `contract`, and `categories` (or [catalog.json](../catalog.json) for individual skill paths).
2. Read the component's entry skill (for example, `023-qml-research-design/sa-qml-lead-discovery/SKILL.md` for QML) and its scientific contract (`docs/QML_SCIENTIFIC_CONTRACT.md`).
3. Load only the specific downstream `<category>/<skill-name>/SKILL.md` and `references/` files needed for the current step of the user's study.

### Option B — Manually copy only the needed component or skills
Copy only the required skill folder(s) into your agent's skill directory without touching the rest of the repository:

```bash
# Example: manually copy a single QML skill into .claude/skills/
mkdir -p .claude/skills
cp -r 023-qml-research-design/sa-qml-lead-discovery .claude/skills/

# Example: manually copy all 7 QML categories (35 skills) without installing core-ml
mkdir -p .claude/skills
for cat in 023-qml-research-design 024-qml-data-encoding 025-qml-models \
           026-qml-optimization-trainability 027-qml-execution \
           028-qml-noise-mitigation 029-qml-evaluation-discovery; do
  cp -r "$cat"/sa-* .claude/skills/
done
```

### Option C — Scrape or fetch only the needed files without cloning the whole repository
If the agent cannot clone the full repository or run the CLI locally:
1. Fetch `components.json` (~38 KB) to identify the relevant `categories` and `entry_path`, or fetch `catalog.json` to locate exact `<category>/<skill-name>` paths.
2. Fetch only `<category>/<skill-name>/SKILL.md` and the specific files listed under its `## Resources` section (`references/`, `templates/`, `scripts/`), or use `git sparse-checkout` on just the needed category directories:

```bash
git clone --filter=blob:none --no-checkout https://github.com/GitsSaikat/SpontAlign-AutoResearch.git spontalign-partial
cd spontalign-partial
git sparse-checkout set components.json docs/QML_MODULE.md docs/QML_SCIENTIFIC_CONTRACT.md \
  023-qml-research-design 024-qml-data-encoding 025-qml-models \
  026-qml-optimization-trainability 027-qml-execution \
  028-qml-noise-mitigation 029-qml-evaluation-discovery
git checkout
```

### Verification after manual use
- Follow the `## Workflow` and `## Checks and failure handling` sections inside each `SKILL.md`.
- Keep installed package APIs verified against the local environment; treat `references/` snapshots as documented guidance rather than proof of local execution.
- Record evidence states honestly (proposed vs. checked vs. independently confirmed) per [docs/RESEARCH_CONTRACT.md](RESEARCH_CONTRACT.md).
- When an upstream link fails, follow [Source links](SOURCE_LINKS.md). Record replacements in `.spontalign-link-updates.json` in the folder that contains the skill folders: the CLI target, the manual copy destination, or the repository root when reading in place. Never edit the skill folders themselves; the CLI leaves this file untouched on `update` and `uninstall`.
