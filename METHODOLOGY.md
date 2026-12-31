# Methodology

This investigation was conducted on 2026-12-31 by an orchestrated swarm of ten
specialist research lanes plus a separate verification wave, working against primary
records. This document states what was done, what was measured, and what the evidence
grading means, so that a sceptical reader can re-run every number.

## 1. Questions decomposed into testable claims

Each sub-question in the brief was turned into discrete claims with a test:

| Question | Test applied | Where answered |
|---|---|---|
| How is cancer research funded? | NIH/NCI appropriations from agency pages; NIH RePORTER award counts; industry R&D totals | `research/public-funding.md` |
| Do companies influence research priorities? | Documented mechanisms (sponsorship of trials, sponsored secondary analyses, panel membership); sponsorship-bias meta-analysis; COI records | `research/pharmaceutical-economics.md` |
| Do profitable treatments get disproportionate attention? | Approval counts by endpoint type; share of approvals without OS gain; launch prices; repurposing investment | `research/treatment-effectiveness.md` |
| Do unfavourable trials go unpublished? | Registry counts of completed trials without results; timeliness; published registry-vs-paper comparisons | `research/clinical-trial-transparency.md` |
| Are effective treatments overlooked? | Test of named claims (aspirin/Lynch, repurposed generics, "suppressed cures") against trial records and regulator files | `research/unpublished-research.md` |
| Is there fabrication/manipulation? | Retraction and correction notices read individually; image-duplication prevalence study; mass retractions; paper-mill analyses | `research/scientific-integrity.md` |
| Do financial incentives create conflicts? | Disclosed funding text of every cited trial; documented cases; Open Payments aggregates | cross-cutting, `data/findings.csv` |
| Credible suppression/misleading marketing cases? | Case-by-case, only where a primary record shows withholding; hidden-cure narratives tested for any primary evidence | `research/unpublished-research.md` |

## 2. What "primary record" means here

Ranked, and the rank is recorded in `SOURCES.md`:

1. Trial registration record (ClinicalTrials.gov v2 JSON) and its posted results.
2. The peer-reviewed publication (DOI, journal, dates) — retrieved via Crossref/OpenAlex
   metadata and, where open, the publisher's own text.
3. Retraction, correction, expression-of-concern or editor's-note text on the publisher's page,
   and the Crossref `update-to` relation.
4. Regulatory records: FDA approval/withdrawal notices, FDA advisory documents, Federal Register
   notices, CMS datasets, SEC filings (10-K, 8-K), NIH RePORTER award records, NIH/NCI budget pages.
5. Systematic reviews / meta-analyses (a primary record for the pooled effect, not for the
   individual trial).
6. Peer-reviewed analyses of databases (e.g. an analysis of Open Payments). Used as a source for
   the analysis, labelled as secondary to the underlying database.
7. Journalism, press releases, blogs, Wikipedia — pointers only. Never the evidence for a claim.

## 3. Evidence categories

Every finding in `data/findings.csv` carries exactly one `category`:

- `documented-misconduct` — a primary record (retraction notice establishing fabrication, court
  or regulator finding) establishes misconduct.
- `conflict-of-interest` — a disclosed or documented financial relationship exists; the
  relationship is a fact, distortion is not implied.
- `poor-methodology` — design or reporting weakness measurable in the record (e.g. endpoint
  switching, surrogate-only endpoint, no blinding), not misconduct.
- `failed-treatment` — a therapy did not show the claimed benefit in a controlled human trial.
- `commercial-decision` — a documented business decision (price, discontinuation, indication
  withdrawal) with no evidence of improper intent.
- `deliberate-suppression` — reserved for cases with a primary record of intentional withholding.
- `unsupported-conspiracy` — a claim with no primary evidentiary support after testing.
- `structural-fact` — a documented quantity or structure (budget, revenue, rate).

Finding `status`:

- `CONFIRMED` — primary record plus independent corroboration (a second record or source).
- `SUPPORTED` — one primary record, or multiple credible secondary sources, not independently
  corroborated.
- `UNRESOLVED` — evidence incomplete or contradictory.
- `DISPROVEN` — the claim was tested and the record does not support it.

`confidence` (HIGH/MEDIUM/LOW) is about the reliability of the *finding*, not the strength of
the allegation: a DISPROVEN finding with a strong record is HIGH confidence.

## 4. Numbers computed for this investigation (original work)

| Analysis | Script | Output |
|---|---|---|
| Completed cancer trials vs results posted on the registry | `scripts/trial_comparison.py` + lane B1's sweep | `data/trials.csv`, `data/trials_enriched.json` |
| DOI verification, retraction flagging | `scripts/publication_verification.py` | `data/publications_checked.json` |
| Source URL resolution | `scripts/source_validation.py` | `data/source_checks.json` |
| Findings merge + schema validation | `scripts/aggregate_findings.py` | `data/findings.csv`, `data/findings.json` |

Reports of counts from the ClinicalTrials.gov v2 API are reproducible from the exact query
strings recorded in the relevant lane report and in `research/clinical-trial-transparency.md`.

## 5. What this investigation did NOT do

- No systematic review of the cancer literature; ~40 publications were read at abstract or
  full-text level, chosen as landmarks or as the studies that measured the phenomenon.
- No re-analysis of trial-level patient data (not available).
- No forensic image analysis by this investigation: image-duplication prevalence is taken from
  the published studies that measured it; individual cases are taken from the publishers' own
  notices, which were read. Where a notice does not state a cause, none is asserted.
- No inference of intent from financial relationships, prices, or profits. Those are recorded as
  structural facts.
- Where an allegation rests only on secondary reporting and no primary record could be retrieved,
  it is labelled `UNRESOLVED` and the gap is listed in `reports/unresolved-questions.md`.

## 6. Known limitations

See `report.md` §11 and `reports/unresolved-questions.md`. The main ones: registry counts cannot
separate FDAAA-applicable from exempt trials; Crossref relation data lags publisher notices by
days; some publisher and agency pages block automated fetching and were recorded as blocked;
revenue figures are self-reported by companies.
