# Changelog

## Unreleased

### Source-link recovery
- **Agent protocol in every bundle.** Every skill's `references/research-contract.md` (identical to [RESEARCH_CONTRACT.md](RESEARCH_CONTRACT.md)) now has a "Source links" section:
  - Agents choose the recorded link and recover a moved page from the old link within the same upstream project, in at most five attempts.
  - They record replacements or failed searches in `.spontalign-link-updates.json` next to the installed skills, never inside skill folders.
  - Full guide: [SOURCE_LINKS.md](SOURCE_LINKS.md).
- **Maintainer fold-back.** New [`scripts/apply_link_updates.py`](../scripts/apply_link_updates.py):
  - Validates collected updates, optionally checking each new link with `--check`.
  - Annotates matching skill records with `current_url`, `url_status`, `url_checked_at`, `url_update_method` and `url_update_evidence`.
  - Never changes the original `url`, source hashes or line extents.
  - Registers each applied update in [`domains/link-updates.json`](../domains/link-updates.json).
- **Validation.**
  - `npm run validate` now checks that every bundled contract matches the shared contract, and that link annotations and registry entries are well formed.
  - The agent-local link file is git-ignored and excluded from `integrity.json`.
- **Tests.** 9 new Python tests (`tests/test_link_updates.py`) and 1 new Node installer test, which confirms the link file survives `install`, `update` and `uninstall`. Totals: 41 Node tests and 103 Python tests.

## 1.0.0 — Initial Public Release (2026-12-01)

First public release of **SpontAlign-Autoresearch** by **GitsSaikat** (SpontAlign).

### Highlights
- **1,077 scientific research skills across 186 categories**, organized into **20 standalone components** ([components.json](../components.json)):
  - Shared Research & Machine Learning (`core-ml`, 144 skills)
  - Quantum Machine Learning (`qml`, 35 skills), Quantum Error Correction (`qec`, 34 skills), Quantum Key Distribution (`qkd`, 38 skills), and Quantum Hardware Architectures (`qha`, 46 skills)
  - Computational Complexity (`cc`, 40 skills), ML & AI Theory (`mlt`, 50 skills), and ML & GPU Research (`ml-gpu`, 20 skills)
  - Research Data Engineering (`de`, 60 skills), Data Generation, Verification & Analysis (`dgv`, 76 skills), and Agents, Security & Predictive Research (`agent-security`, 14 skills)
  - AI for Social Science (`ss`, 76 skills), Economics (`econ`, 66 skills), and Finance (`fin`, 68 skills)
  - Physics (`phy`, 70 skills), Biology (`bio`, 76 skills), Chemistry (`chem`, 71 skills), and Photonics, Optics & Electromagnetism (`photonics`, 64 skills)
  - Journal Manuscript Writing (`journal-writing`, 15 skills) and Simulated Peer Review (`peer-review`, 14 skills)
- **Agent-friendly modular CLI (`packages/spontalign-autoresearch`):**
  - Dependency-free local Node.js 18+ installer supporting `--components` (`--modules`, `--domains`), `--categories`, `--skills`, and `--all`, plus `components` and `recommend "<topic>"` discovery commands.
  - Actionable zero-install **Manual fallback** guidance on CLI failures ([AGENT_INSTALL.md](AGENT_INSTALL.md)), allowing coding agents to read, copy, or scrape self-contained skill folders directly without blocking.
  - Per-target ownership lock, atomic staging/rollback, symlink and path-traversal protection, and backward-compatible alias resolution (`3,103` selectors including all `98` seed renames in [MIGRATION.md](MIGRATION.md)).
- **Provenance-only public distribution:**
  - Every skill bundle is self-contained with scientific contracts, study templates, positive operation scopes, and upstream URL/version provenance pointers—with **no** redistributed third-party documentation mirrors, upstream source snapshots, publisher PDFs, or package archives.
- **Cross-platform verification suite:**
  - 21 structural, domain, and provenance-compliance validators (`npm run validate`), 40 Node installer tests (`node --test`), and 94 Python unit tests (`python -m unittest discover -s tests -p "test_*.py"`) passing on Linux, macOS, and Windows.

This is a source release, not an npm publication or certification of host/runtime compatibility.
