# Contributing

Preserve the original 23 categories. Domain extensions may add explicit category groups with module metadata, source provenance, and validation.
Use unique `sa-` action names and specific task descriptions. Write inputs, an executable
workflow, domain-specific checks, failure handling, and concrete outputs. Put detailed
examples in references and verify version-dependent APIs before promoting them to active guidance.

Update `catalog.json`, `components.json`, `migration.json`, `docs/SKILL_INDEX.md`, and
`.claude-plugin/marketplace.json` together, then regenerate `integrity.json` with
`python3 scripts/update_integrity.py`. Preserve aliases for renamed public names. Keep each
skill self-contained, retain upstream URL/version/license provenance metadata, and never
commit third-party documentation mirrors, scraped vendor manuals, archives, PDFs, or LaTeX
style packages. New files require real use cases rather than count inflation.

Run the full verification suite before opening a PR:

```bash
npm run validate
node --test
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Add targeted tests when changing installer ownership, parsing, component selection, migration,
or integrity behavior. Structural validation is not evidence that a scientific method works.
Document any task-level evaluation separately.
