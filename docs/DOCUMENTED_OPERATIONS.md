# Documented operations

Each of the 1,077 skills selects operations through its bundled `references/documented-scope.md`, `references/source-use.json`, and upstream provenance pointers (`references/source-excerpts.json` and `references/documented-definitions.json` where applicable). The scientific workflow starts with a question, competing explanations, a discriminating test, and an evidence-based next decision. Tools implement the selected operations.

## Provenance-only external references (no third-party redistribution)

To respect upstream copyrights, commercial vendor terms, and third-party software licenses, **this public repository does not redistribute verbatim third-party documentation mirrors, scraped vendor manuals, upstream source files, notebooks, publisher or conference PDFs, third-party LaTeX `.sty`/`.bst` packages, or package archives.** Concise MIT-licensed inherited reference notes in `core-ml` carry the original MIT permission notices in `LICENSE` and are treated as historical guidance subordinate to the active `SKILL.md` workflow and live installed APIs.

Instead, each skill's reference metadata retains:
- **Upstream identity & URLs:** canonical source IDs, official documentation URLs, titles, version/commit pins, and license links (`sources/*/manifest.json`, `sources/*/source_pins.json`, `sources/*/task-section-index.json`, and per-skill `references/`).
- **Content role classification:** `definition` / `defined_operation` vs. `context` vs. `provenance`, so agents know which upstream API references govern executable operations versus background context.

Before executing any third-party API or workflow, agents and users should consult the linked official upstream documentation and verify exact signatures against the locally installed package version. Keep measured results, numerical checks, and independent scientific confirmation distinct.

When a recorded link fails, follow [Source links](SOURCE_LINKS.md): recover the current page from the old link within the same upstream project, record the replacement in `.spontalign-link-updates.json`, and never edit installed skill files.
