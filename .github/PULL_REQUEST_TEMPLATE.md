## Summary
Describe the changes and motivation concisely.

## Checklist
- [ ] Preserved existing skill names, paths, and legacy aliases (`catalog.json`, `migration.json`, `components.json`).
- [ ] Kept every modified or added skill bundle self-contained.
- [ ] No third-party documentation mirrors, upstream source archives, or verbatim copyrighted excerpts added (upstream URLs and provenance metadata only).
- [ ] Updated `integrity.json` (`python scripts/update_integrity.py`) if release files changed.
- [ ] Ran `npm run validate` (21/21 validators passing).
- [ ] Ran `node --test` and `python -m unittest discover -s tests -p "test_*.py"`.
