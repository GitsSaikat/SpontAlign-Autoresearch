# Project instructions

Read CLAUDE.md for repository context. The user controls task scope. Catalog changes must update skill-index and migration metadata. Each skill bundle must be self-contained. Treat inherited reference snapshots as historical examples and verify installed APIs before execution.

## Installing and using this library (for AI agents)

- **Install only the standalone component(s) needed for the current task.** Read [components.json](components.json) or run `node packages/spontalign-autoresearch/bin/cli.js components --json` (or `recommend "<topic>" --json`). Each of the 20 components works as an independent unit — for example, QML research only needs `--components qml` (35 skills) and does **not** require `core-ml` (144 skills) or `--all` (1,077 skills).
- **Follow [docs/AGENT_INSTALL.md](docs/AGENT_INSTALL.md)** to choose components by necessity (`--components`, `--categories`, or `--skills`).
- **Manual / zero-install fallback:** If installation fails for any reason (missing Node.js, integrity mismatch, ownership conflict, read-only/sandboxed filesystem, or unsupported host layout), **do not stop the user's research**. Every `<category>/<skill-name>/` directory is self-contained: read `SKILL.md` with its local `references/`, `templates/`, and `scripts/` directly in place, copy only the needed skill folder(s) manually, or fetch/scrape just those files from the repository using `components.json` / `catalog.json`.
- **Upstream links:** Follow the "Source links" section of each skill's `references/research-contract.md` ([docs/SOURCE_LINKS.md](docs/SOURCE_LINKS.md)). Check `.spontalign-link-updates.json` first. If a link fails, recover the current page from the old link within the same upstream project, then record the replacement or failed search in that file. Never edit installed skill files.

