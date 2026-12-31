# cancer-research-transparency

An independent, evidence-first investigation into cancer research funding, clinical trial
transparency, pharmaceutical financial incentives, scientific integrity, treatment effectiveness
and the accessibility of cancer treatments.

**Date of investigation: 2026-12-31.** No funding, no sponsor, no institutional affiliation.
Every finding points to a primary source that a sceptical reader can open in one hop.

## Start here

**Plain-language front page:** [`index.html`](index.html) (open in a browser) · **one-pager:**
[`PLAIN_SUMMARY.md`](PLAIN_SUMMARY.md) · **full report:** [`report.md`](report.md)

| If you want… | Open |
|---|---|
| The whole answer | [`index.html`](index.html) (cards, filters) or [`report.md`](report.md) — 12 sections |
| The corrections made after verification | [`CHANGELOG.md`](CHANGELOG.md) |
| What was actually measured | [`METHODOLOGY.md`](METHODOLOGY.md) |
| The evidence database | [`FINDINGS.md`](FINDINGS.md) (104 findings) and [`data/findings.csv`](data/findings.csv) |
| Every source | [`SOURCES.md`](SOURCES.md) — 185 URLs, publisher, date, what it evidences |
| Topic detail | [`research/`](research/) — six write-ups |
| The independent re-checks | [`reports/verified-cases.md`](reports/verified-cases.md) — 24 claims re-tested, 20 VERIFIED, 4 corrected |
| What could not be established | [`reports/unresolved-questions.md`](reports/unresolved-questions.md) |
| How the work was organised | [`AGENT_ASSIGNMENTS.md`](AGENT_ASSIGNMENTS.md), [`PROJECT_STATUS.md`](PROJECT_STATUS.md) |

## The findings in six lines

1. **8,620 of 13,086 completed cancer trials (65.9%) have no results posted** on
   ClinicalTrials.gov; the FDA has issued **11 notices of noncompliance in the whole history** of
   the reporting regime (`B1-LTR-001`, `B1-LTR-005`).
2. **Industry sponsorship is associated with favourable results** (RR 1.27) and conclusions
   (RR 1.34) in the Cochrane pooling — but endpoint switching is **not** worse in industry trials
   (adjusted OR 0.22) and advisory-committee conflicts are not associated with votes
   (`A2-LTR-001`, `B2-LTR-004`, `A2-LTR-007`).
3. **Keytruda was 45.9% of Merck's FY2024 revenue** and the "buybacks instead of R&D" claim is
   DISPROVEN for FY2024; R&D was 28.0% of revenue (`A1-PHARMA-001/004`).
4. **Treatment benefit ranges from 26%→52% five-year overall survival in melanoma to a 2.7-month
   median survival gain across 68 EMA approvals**, with 49% still uncertain after 5.4 years
   (`C1-LTR-001`, `C1-LTR-011`).
5. **Image duplication is 3.8% of 20,621 Western-blot papers**; Dana-Farber requested 6
   retractions and 31 corrections in January 2024; retraction is not proof of fraud
   (`D1-FRAUD-001`, `D1-FRAUD-002`, `D1-FRAUD-010`).
6. **No documented case of deliberate suppression of a cancer treatment was found.** The
   "suppressed cure" narratives (antineoplastons, Laetrile, DCA) fail against their own records
   (`E1-LTR-005/008/009`, DISPROVEN).

## Structure

```
report.md              the final report (12 sections)
METHODOLOGY.md         question decomposition, evidence grading, what was not done
FINDINGS.md            all 104 findings by status
SOURCES.md             185 sources, lane-prefixed ids
data/                  findings.csv|json, trials.csv, trials_enriched.json, publications.csv,
                       publications_checked.json, financial-disclosures.csv, source_checks.json
research/*.md          six topic write-ups with per-finding detail
reports/               executive-summary.md, verified-cases.md, unresolved-questions.md
scripts/               trial_comparison.py, publication_verification.py, source_validation.py,
                       aggregate_findings.py, build_sources.py, build_research_md.py,
                       apply_verification.py
index.html             plain-language front page, generated from reports/findings.json
dashboard.json         the wording on that page
PLAIN_SUMMARY.md       one-page summary, no jargon
CHANGELOG.md           every correction and why
tests/                 test_data_integrity.py (13 checks, stdlib unittest)
.github/workflows/     CI: tests + front-page freshness + register consistency
team-work/             the 10 lane reports + 5 verification lanes (raw working record)
```

## Evidence grading

- **CONFIRMED** — primary record plus independent corroboration.
- **SUPPORTED** — one primary record, or multiple credible secondary sources, not independently corroborated.
- **UNRESOLVED** — evidence incomplete or contradictory.
- **DISPROVEN** — the claim was tested and the record does not support it.

Categories: `documented-misconduct`, `conflict-of-interest`, `poor-methodology`, `failed-treatment`,
`commercial-decision`, `deliberate-suppression` (no finding met this bar), `unsupported-conspiracy`,
`structural-fact`, `treatment-effectiveness`, `scientific-integrity`.

## Reproduce

```bash
python3 scripts/aggregate_findings.py      # merge team-work/*/findings.json -> data/findings.csv|json
python3 scripts/build_front_register.py    # data/findings.json -> reports/findings.json
python3 scripts/make_dashboard.py          # reports/findings.json + dashboard.json -> index.html
python3 scripts/build_sources.py           # team-work/*/sources.md -> SOURCES.md + metadata.json
python3 scripts/build_research_md.py       # data/findings.json -> research/*.md + FINDINGS.md
python3 scripts/trial_comparison.py        # re-fetch 19 trials from ClinicalTrials.gov v2
python3 scripts/publication_verification.py # verify 60 DOIs on Crossref/OpenAlex/PubMed
python3 scripts/source_validation.py       # re-check every URL in SOURCES.md
python3 -m unittest discover -s tests      # 13 integrity checks
```

Stdlib only. No API keys needed.

## Licence and reuse

MIT (`LICENSE`). Reuse the data and scripts freely. Quote the finding ids so the trail survives.

## What this is not

It is not an accusation against any named company or person. A conflict, a price, a withdrawal or
a retraction is a documented fact; none of them is evidence of intent. Where the record does not
establish something, the report says so.
