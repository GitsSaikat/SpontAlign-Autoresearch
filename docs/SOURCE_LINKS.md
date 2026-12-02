# Source links: finding, recovering and updating upstream references

Skills in this library do not bundle third-party documentation. Each skill's
`references/*.json` records point to upstream pages by `url`, title or label, and source ID.
Upstream sites move pages, rename branches and retire versions, so links decay. This guide
explains how agents choose, recover and record links, and how maintainers fold the
recorded fixes back into the repository.

The binding agent instructions are the **Source links** section of
[RESEARCH_CONTRACT.md](RESEARCH_CONTRACT.md). Every skill bundle carries an identical copy
at `references/research-contract.md`, so the protocol works even when only one skill folder
is installed or copied.

## For agents

1. **Choose the link.** Use the first one that applies:
   1. an entry in `.spontalign-link-updates.json` whose `original_url` equals the record's
      `url`;
   2. the record's own `current_url` (added by maintainers, see below);
   3. the record's `url`.
2. **Use it.** Prefer `definition` sources for executable operations, rendered
   documentation pages over raw `.ipynb` JSON, and commit-pinned links over branch links.
   `start_line`, `end_line`, `file`, `source_file` and `original_file` describe internal
   copies that are not distributed. Do not use them to locate content on the live page.
3. **If it fails, recover it from the old link** (at most five attempts):
   1. follow redirects;
   2. try the same path on the current documentation host or version;
   3. find the same file or title in the upstream repository;
   4. search the project's documentation for the recorded title;
   5. use an archived snapshot, labelled as archived.

   Accept only the same upstream project, its official docs host or a declared successor,
   with matching topic and version.
4. **Record the outcome** in `.spontalign-link-updates.json`, whether it is a replacement or
   a failed search. Never edit files inside an installed skill folder: the installer
   verifies their hashes, and `update`/`uninstall` would refuse with *Locally modified
   destination*.

### Where the file lives

| How the skills are used | `.spontalign-link-updates.json` location |
|---|---|
| Installed with the CLI (`--target DIR`, `--local`, `--agents …`) | The skills directory that contains the skill folders, next to `.spontalign-autoresearch.json` |
| Skill folders copied manually | The folder that contains the copied skill folders |
| Read in place from a clone of this repository | The repository root (git-ignored and excluded from `integrity.json`) |
| Any of the above but read-only | The project working directory (mention it in the report) |

The CLI never reads, changes or removes this file, so it persists across `install`,
`update` and `uninstall`.

### File format

```json
{
  "schema_version": 1,
  "updates": [
    {
      "original_url": "https://docs.example.org/en/latest/examples/Old_Tutorial.ipynb",
      "current_url": "https://docs.example.org/en/stable/examples/new-tutorial.html",
      "status": "moved",
      "method": "same-host",
      "evidence": "Old URL returns 404; same docs host, title matches the recorded label",
      "checked_at": "2026-12-02",
      "skill": "sa-example-skill",
      "source_id": "example:3"
    }
  ]
}
```

| Field | Required | Meaning |
|---|---|---|
| `original_url` | yes | The record's `url` exactly as bundled. It is the lookup key, with one entry per URL. |
| `current_url` | yes (`null` if `unavailable`) | The working replacement. |
| `status` | yes | `moved` (new live location), `archived` (only an archived snapshot exists) or `unavailable` (nothing found). |
| `method` | yes unless `unavailable` | `redirect`, `same-host`, `upstream-repo`, `docs-search` or `archive`. |
| `evidence` | yes | A short note on why the replacement is the same material. |
| `checked_at` | yes | ISO date of the check. Newer entries win. |
| `skill`, `source_id` | recommended | Where the link was met, for reviewers. |

If a recorded `current_url` later fails too, search again and update the same entry. Keep
`original_url` unchanged.

## For maintainers: folding updates back into the repository

Collect `.spontalign-link-updates.json` files from users or agents (for example attached to an
issue or PR), then run:

```bash
python3 scripts/apply_link_updates.py path/to/.spontalign-link-updates.json --check --dry-run
python3 scripts/apply_link_updates.py path/to/.spontalign-link-updates.json --check
python3 scripts/update_integrity.py
npm run validate && node --test && python3 -m unittest discover -s tests -p "test_*.py"
```

[`apply_link_updates.py`](../scripts/apply_link_updates.py) does the following:

- **Validates every entry.** If any entry is malformed, matches no skill, or (with
  `--check`) has a `current_url` that does not answer HTTP < 400, it writes nothing.
- **Annotates every matching record** in every skill bundle. Records match through `url`,
  `source_url`, `requested_url`, `resolved_url`, `final_url` or `repository`. The script adds
  `current_url`, `url_status`, `url_checked_at`, `url_update_method` and
  `url_update_evidence`.
- **Keeps provenance intact.** The original `url`, source hashes and line extents are never
  changed, so provenance and the source-index validators stay intact.
- **Preserves each file's exact JSON formatting.** It also refreshes any `sha256` in
  `source-use.json` that covers a changed context resource.
- **Registers the update** in [`domains/link-updates.json`](../domains/link-updates.json),
  with the number of records updated and any Markdown files that mention the old URL.
  Markdown files are reported, not rewritten.

`npm run validate` checks two things related to links:
- every bundled `research-contract.md` matches `docs/RESEARCH_CONTRACT.md`;
- every link annotation and registry entry is well formed.
