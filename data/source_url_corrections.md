# Source URL corrections found by automated validation

`scripts/source_validation.py` checked 189 URLs in `SOURCES.md` and `data/findings.csv`.
60 did not return 200 to the automated client:

| Status | Count | Explanation |
|---|---|---|
| 403 | 55 | Bot mitigation on publisher / agency sites (AACR, JAMA, Health Affairs, GAO, nih.gov, some FederalRegister HTML). The research lanes fetched these with a browser-like client or via PubMed / Europe PMC / Crossref. Static blocks, not dead links. |
| 404 | 4 | Resolved below: three were artefacts of the checker, one is a moved FDA path. |
| 405 | 1 | `https://api.reporter.nih.gov/v2/projects/search` is a POST-only endpoint; it works when POSTed to. |

## Resolved 404s

| Listed URL | Status | Resolution |
|---|---|---|
| `https://doi.org/10.1016/S0140-6736(16` | checker artefact | The full DOI URL `https://doi.org/10.1016/S0140-6736(16)32616-2` returns 200 (HERA 10-year, `C1-LTR-005`). The checker truncated the URL at the parenthesis. |
| `https://doi.org/10.1016/S0140-6736(23` | checker artefact | Full URL `https://doi.org/10.1016/S0140-6736(23)02268-7` returns 200 (mRNA-4157 phase 2b, `C3-LTR-007`). |
| NIH Xtandi march-in decision (2023), listed with a trailing `.pdf` | 404 with `.pdf` | The live document is `https://www.techtransfer.nih.gov/sites/default/files/documents/pdfs/NIH_Decision_Xtandi_March-In_Request(2023)` (no extension) → 200, PDF. Cited by `F1-PUB-006`. |
| `https://www.fda.gov/science-research/clinical-trials-and-human-subject-protection/clinicaltrialsgov-compliance` | 404 | FDA moved the page. Live path: `https://www.fda.gov/science-research/fdas-role-clinicaltrialsgov-information/clinicaltrialsgov-notices-noncompliance` → 200 (the Notice of Noncompliance table used for `B1-LTR-005`). |

Checked 2026-12-31. Full results: `data/source_checks.json`.
