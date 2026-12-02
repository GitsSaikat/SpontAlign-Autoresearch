# SpontAlign-Autoresearch contributor context

Package author: **GitsSaikat** (SpontAlign). Preserve this author credit in package metadata, citations and public documentation. Retain the original attribution of the seed and third-party material.

Use catalog.json: 1077 skills in 186 categories. The photonics, optics and electromagnetism module adds 64 skills in ten categories and extends 15 prior workflows. Read docs/RESEARCH_CONTRACT.md and relevant domain scientific contracts. Preserve all prior names/paths/aliases/source hashes. Run npm run validate (all 21 structural and domain validators), node --test and python -m unittest discover -s tests -p "test_*.py". Distinguish structural, numerical, API, full solver, task and experimental validation.

## Documented operations

All 1,077 skills include an operation scope and source-use record referencing upstream URLs and provenance metadata. Select documented definitions for executable operations, context for interpretation, and provenance for attribution. See [documented operations](docs/DOCUMENTED_OPERATIONS.md). Names, paths, and aliases remain stable.

Moved upstream links follow [source links](docs/SOURCE_LINKS.md):
- Agents record replacements in `.spontalign-link-updates.json`, outside skill folders.
- Maintainers apply them with `scripts/apply_link_updates.py`. The script adds `current_url` annotations and never rewrites the original `url` or source hashes.
- Every bundled `references/research-contract.md` must stay identical to `docs/RESEARCH_CONTRACT.md`.

## ML/GPU research module

Added 20 focused workflows across six categories and enriched 13 existing research workflows. Select documented operation definitions, test a known-answer case, and preserve independent scientific confirmation. Run `npm run validate` (which runs all 21 validators including `scripts/validate_ml_gpu_module.py`).

See [agent, security and predictive research](docs/AGENT_SECURITY_MODULE.md) for the 14 new methods and 17 extensions.

For journal manuscript work, ask for an unknown target journal before drafting and follow docs/JOURNAL_MANUSCRIPT_CONTRACT.md.

For peer-review simulation, follow docs/PEER_REVIEW_SIMULATION_CONTRACT.md; preserve first-pass isolation and distinguish simulated outcomes from real decisions.

For optical and electromagnetic research, follow docs/PHOTONICS_SCIENTIFIC_CONTRACT.md and the task-local source definitions.

## Agent-friendly modular installation and manual fallback

Each of the 20 domain components in [components.json](components.json) is a standalone unit — choose only the component(s) needed for the task (e.g., `--components qml` without `core-ml`) and avoid `--all` unless requested. See [docs/AGENT_INSTALL.md](docs/AGENT_INSTALL.md). If installation fails for any reason, do not block the task: read, copy, or scrape only the needed self-contained `<category>/<skill-name>/` folders directly.

