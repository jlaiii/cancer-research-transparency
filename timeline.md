# Timeline of the investigation

All dates 2026-12-31 unless noted. Source/decision trail for the project itself.

| Time (UTC) | Event | Artifact |
|------------|-------|----------|
| 16:17 | Environment inspected: GitHub auth as `jlaiii` works, ClinicalTrials.gov v2 / Crossref / OpenAlex / NIH RePORTER reachable; `gh` not installed (API used directly) | terminal log |
| 16:19 | Case folder created; 10 lane directories; shared brief written (evidence rules, JSON schema, API recipes) | `team-work/00_SHARED_BRIEF.md` |
| 16:21 | Wave 1 dispatched: 10 lanes (A1, A2, B1, B2, C1, C2, C3, D1, E1, F1) as one concurrent batch, delegation `deleg_40994303` | `AGENT_ASSIGNMENTS.md` |
| 16:26 | Public repository created via GitHub API: `jlaiii/cancer-research-transparency` | GitHub API |
| 16:27–16:28 | METHODOLOGY.md, LICENSE, requirements.txt, .gitignore, RESEARCH_QUEUE.md written | files |
| 16:32–16:40 | Wave 1 returns: 104 findings, 185 sources; 10/10 lanes completed | `team-work/*/` |
| 16:40 | Aggregation run; lane C3 topic/category fields normalised (lane had put category names in both fields) | `scripts/aggregate_findings.py` |
| 16:41 | 60 DOIs extracted to `data/publications.csv`, verified on Crossref/OpenAlex/PubMed; 3 retraction records flagged | `data/publications_checked.json` |
| 16:43 | 19 trials curated into `data/trials.csv`, re-fetched live from ClinicalTrials.gov v2: 13 with results, median 424 days (n=13); NCT03099499 lag 2,226 days reproduced independently | `data/trials_enriched.json` |
| 16:45 | 20-row financial disclosures CSV built from 10-K / CMS / NCI sources | `data/financial-disclosures.csv` |
| 16:46 | Wave 2 dispatched: 5 verification lanes (G1–G5), 24 claims, claims files written per lane | `team-work/G*-claims.md` |
| 16:47–16:49 | Verification returns: 20 VERIFIED, 4 PARTIALLY-VERIFIED, 0 CONTRADICTED | `team-work/G*-verify/` |
| 16:50 | Corrections applied to findings (Wouters 2022 correction; DiMasi time-cost label; Marquart attribution; 538-day subset) | `scripts/apply_verification.py` |
| 16:52 | Consolidated SOURCES.md (185 unique URLs) and metadata.json built | `scripts/build_sources.py` |
| 16:54 | research/*.md (6 files, 104 findings) and FINDINGS.md generated | `scripts/build_research_md.py` |
| 16:56 | report.md (12 sections), README, executive summary, verified-cases, unresolved-questions written | files |
| 17:00 | Tests (13) run; source validation; repo committed and pushed | git |

## Subject-matter timeline (selected, from findings)

| Date | Event | Finding |
|------|-------|---------|
| 2011-11-18 | FDA withdraws bevacizumab's breast-cancer indication (decision effective) | `B2-LTR-008` |
| 2015-11-09 | ORI publishes research misconduct finding against Anil Potti | `D1-FRAUD-004` |
| 2015 | NIH grants Kite exclusive licence to CD19 CAR patent family | `F1-PUB-005` |
| 2017-04 | Tumor Biology retracts 107 articles (fake peer review) | `D1-FRAUD-006` |
| 2018-09-13 | José Baselga resigns from MSK over undisclosed payments | `A2-LTR-003` |
| 2019-03-25 | Duke $112.5m False Claims Act settlement (separate matter) | `D1-FRAUD-005` |
| 2020 | CAPP2 10-year results published (aspirin, Lynch syndrome, HR 0.65) | `E1-LTR-001` |
| 2021-03 | Atezolizumab's bladder-cancer indication withdrawn after accelerated approval | `C2-010` |
| 2023-03-21 | NIH denies Xtandi march-in petition | `F1-PUB-006` |
| 2024-01-22 | Dana-Farber requests 6 retractions and 31 corrections | `D1-FRAUD-002` |
| 2024-02-05 | HHS denies Xtandi march-in appeal | `F1-PUB-006` |
| 2025-08-04 | FDA Notice of Noncompliance, NCT03099499 (ONC201) | `B1-LTR-007` |
| 2026-12-11 | Orange Book data files used for patent counts | `A1-PHARMA-006` |
