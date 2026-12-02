# ML/AI Conference LaTeX Template Directory (Upstream Pointers)

> Provenance-only external template guide. SpontAlign-Autoresearch does not redistribute third-party conference PDFs, `.sty`/`.bst` style packages, or publisher author kits. Always download the latest official style files directly from the target venue before submission.

## Official ML/AI Conference Template Sources

| Conference | Subdirectory Guide | Official Template / Author Kit | Venue Portal |
|---|---|---|---|
| ICML 2026 | `icml2026/README.md` | https://icml.cc/Conferences/2026/AuthorInstructions | https://icml.cc/ |
| ICLR 2026 | `iclr2026/README.md` | https://github.com/ICLR/Master-Template | https://iclr.cc/ |
| NeurIPS | `neurips2025/README.md` | https://neurips.cc/Conferences/2025/CallForPapers | https://neurips.cc/ |
| ACL / EMNLP / NAACL (*ACL) | `acl/README.md` | https://github.com/acl-org/acl-style-files | https://acl-org.github.io/ACLPUB/formatting.html |
| AAAI 2026 | `aaai2026/README.md` | https://aaai.org/authorkit26/ | https://aaai.org/ |
| COLM | `colm2025/README.md` | https://github.com/COLM-org/Template | https://colmweb.org/ |

## Compilation and Submission Checklist

1. Download the official current-year LaTeX kit from the venue link above into your manuscript project directory.
2. Compile locally with `latexmk -pdf main.tex` (or `pdflatex` → `bibtex` → `pdflatex` × 2) or upload the official kit to Overleaf.
3. Verify double-blind anonymization rules (author block, acknowledgments, grant numbers, code links, and self-citation phrasing).
4. Verify page limits, appendix/supplementary rules, ethics/reproducibility checklists, and disallowed LaTeX packages against the live call for papers.

For systems conferences (OSDI, NSDI, ASPLOS, SOSP), inspect the bundled template guide in `sa-write-systems-manuscripts`.
