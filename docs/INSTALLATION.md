# Installation and compatibility

The local CLI requires Node.js 18+. It uses only built-in modules and reads the local
repository; no npm install or account is required. Get the code with
`git clone https://github.com/GitsSaikat/SpontAlign-AutoResearch.git` (or download a
release source archive) and run the commands below from the repository root. The package
directory retains its seed path so existing wrapper scripts can still locate the
CLI file. The CLI is not published to npm in this release.

## For AI agents: choose standalone components by necessity

Every domain in SpontAlign-Autoresearch is an independent unit ([components.json](../components.json), [AGENT_INSTALL.md](AGENT_INSTALL.md)). **Install only the component(s) required for the current research task** — for example, QML research needs only `--components qml` (`35` skills) and does **not** need `core-ml` (`144` skills) or `--all` (`1,077` skills).

```bash
# List all 20 standalone components with selection guidance
node packages/spontalign-autoresearch/bin/cli.js components --json

# Match a research topic to the minimal component(s) and direct file paths
node packages/spontalign-autoresearch/bin/cli.js recommend "quantum circuit barren plateau" --json

# Preview and install only the needed unit(s)
node packages/spontalign-autoresearch/bin/cli.js install --components qml --local --agents claude --dry-run
node packages/spontalign-autoresearch/bin/cli.js install --components qml --local --agents claude
```

`--modules` and `--domains` are accepted as aliases for `--components`. Combine units only when needed (for example `--components qml,journal-writing`).

## Select and inspect

```bash
node packages/spontalign-autoresearch/bin/cli.js list --components qml --json
node packages/spontalign-autoresearch/bin/cli.js list --skills autoresearch --json
node packages/spontalign-autoresearch/bin/cli.js install --categories 011-evaluation --target /absolute/path/to/review-skills --dry-run
```

Selectors accept comma-separated names. Component IDs and aliases (`qml`, `quantum-machine-learning`, `photonics`, `poem`, `core-ml`, etc.), old skill names, folder labels, and full category/skill paths all resolve cleanly. Category names are unchanged. An install requires explicit `--components`, `--categories`, `--skills`, or `--all` (prefer `--components` for unit-level installation).

## Copy to a destination

```bash
node packages/spontalign-autoresearch/bin/cli.js install --components qml --target /absolute/path/to/review-skills
node packages/spontalign-autoresearch/bin/cli.js install --skills sa-design-study-protocols --target /absolute/path/to/review-skills
node packages/spontalign-autoresearch/bin/cli.js list --target /absolute/path/to/review-skills
node packages/spontalign-autoresearch/bin/cli.js update --target /absolute/path/to/review-skills
node packages/spontalign-autoresearch/bin/cli.js uninstall --components qml --target /absolute/path/to/review-skills
```

Use `--local --agents codex,claude` for the corresponding project-local destination
layouts, or `--global --agents ...` for home-directory layouts. The seed's destination
IDs are retained: claude, cursor, codex, gemini, qwen, opencode, openclaw, agents,
hermes, qoder. Default scope is local and default layout is `.agents/skills`.
These are file-layout conveniences; host discovery, platform policies, and actual
host import support require verification in that host. Use managed hosts' import
facilities for managed skills rather than writing over their internal directories.

## Manual fallback if installation fails

If the CLI fails for any reason (missing Node.js, integrity mismatch, unowned destination conflict, read-only/sandboxed environment, or unsupported host layout), **do not block the user's research**. The CLI prints a `Manual fallback` section to `stderr` with exact file paths, and every skill folder (`<category>/<skill-name>/`) is self-contained:

1. Use [components.json](../components.json) or [catalog.json](../catalog.json) to locate only the component or skill folder(s) you need.
2. Read `<category>/<skill-name>/SKILL.md` together with its local `references/`, `templates/`, and `scripts/` directly in place (or fetch/scrape just those raw files from the repository), **or** copy only the needed `<category>/<skill-name>/` directory into your agent's skills folder manually.
3. See [AGENT_INSTALL.md](AGENT_INSTALL.md) for copy commands and `git sparse-checkout` examples.


## Ownership and recovery

The installer keeps `.spontalign-autoresearch.json` in the target directory with
file hashes for owned skill copies. Existing unowned directories and modified owned
files are refused. There is deliberately no force-overwrite flag. Back up or move
local edits explicitly before replacing them. Update without selectors updates
only registered installed skills; uninstall without selectors removes only those
registered unchanged copies. Other files remain untouched.

Operations use a per-target lock, staging, and rollback for caught failures. On a
process crash or power loss, inspect `.sa-operation.lock` and `.sa-stage-*` before
retrying; automatic crash recovery is not implemented. Do not delete staging data
until any backups have been reconciled. Multiple target directories are separate
transactions: an earlier target may have completed if a later one fails.

`integrity.json` detects release file drift; it is not a cryptographic authenticity
signature. After intentional reviewed source changes, run
`python scripts/update_integrity.py`, then the structural validator and tests.

## Seed migration

See [MIGRATION.md](MIGRATION.md) and `migration.json` for all 98 renames. Alias
selection is supported, but old physical paths and private JavaScript module APIs
are not emulated. The seed's interactive installer, upstream auto-update, npm
publication, and Orchestra upload workflows have been replaced. Old `.orchestra`
ownership records and prior installations are never modified automatically.

Install the revised names alongside existing copies, inspect user changes, and
disable old copies through their original manager to prevent duplicate triggering.
The original uploaded seed remains the source archive for historical recovery.

Generated Python bytecode caches and .DS_Store files are ignored and omitted from skill installation; authored files remain protected by ownership checks.

## Standalone domain components (all 20 units)

All 20 components (`core-ml`, `qml`, `qec`, `qkd`, `qha`, `cc`, `mlt`, `de`, `ss`, `dgv`, `econ`, `fin`, `phy`, `bio`, `chem`, `ml-gpu`, `agent-security`, `journal-writing`, `peer-review`, `photonics`) install through the same `--components <id>` selector with zero npm dependencies. Each bundle includes its local scientific contract, method/routing references, templates, and standard-library verification helpers (where applicable).

Run `node packages/spontalign-autoresearch/bin/cli.js components --json` or see [AGENT_INSTALL.md](AGENT_INSTALL.md) and [components.json](../components.json) for the full 20-component directory and entry skills.
