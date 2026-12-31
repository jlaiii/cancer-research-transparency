# Working notes

## How the work was organised

Nine concurrent lanes (A1, A2, B1, B2, C1, C2, C3, D1, E1, F1 — ten in total) each wrote a
report, source index, findings JSON and notes into `team-work/<lane>/`. A second wave of five
verification lanes (G1–G5) re-checked 24 of the highest-stakes claims from primary records
without seeing the originating lane's reasoning. All results were merged by script, not by hand.

## Dead ends and failures recorded

- **ClinicalTrials.gov "History of Changes" endpoint returned HTTP 403.** The v2 API exposes only
  the current protocol record, so "the primary outcome was changed after start" could not be shown
  from the registry record itself. Two documented literature examples were used instead
  (`B2-LTR-010/011`), and the endpoint-switching claim rests on published cohort studies.
- **Retraction Watch CSV mirror 404'd**; no independent paper-mill tag count could be made. The
  paper-mill figure used (`D1-FRAUD-007`) is a single peer-reviewed machine-learning screen with a
  ~30% false-positive caveat stated by its authors.
- **Publisher blocks**: AACR / Cancer Research notice pages (403 / Cloudflare); JAMA full texts
  for two launch-price papers; NEJM full texts (abstracts and Europe PMC used). Recorded per lane
  in `team-work/*/notes.md`.
- **Crossref rate limiting**: 13 of 16 lookups in lane C1 returned 429; dates were taken from
  Europe PMC instead. The final 60-DOI verification run used 1.2 s spacing and completed.
- **FDA warning-letter URL for Burzynski now 404**; an archived PDF and the SEC 10-K were used.
- **`gh` CLI not installed.** Repository creation and verification used the GitHub REST API with
  the token in `~/.git-credentials`.

## Corrections that were caught, and by whom

| Error as first filed | Correct | Caught by |
|---|---|---|
| Wouters 2020 median R&D $985.3m | $1,141.7m after JAMA's 2022 correction; mean $1,559.1m; 63/355 approvals | G3 V10 |
| DiMasi "$1,163m median out-of-pocket" | There is no such median; $1,163m is the mean time (capital) cost | G3 V10 |
| "Haslam & Prasad 4.90%" | Marquart, Chen & Prasad (JAMA Oncol 2018); Haslam & Prasad (JAMA Netw Open 2019) is the checkpoint paper | G5 V22 |
| "538 days, 11.0%" as all-trial figures | Day-precision subset (3,651); all 4,466 give ~555 days, 11.3% | G1 V2 |
| "25 claims tested" | 24 claims (V13 unused) | aggregation check |
| Lane C3 put category names in both `topic` and `category` | Normalised to the allowed sets | aggregation script |
| A DOI in the G3 claims file (10.1073/pnas.1718850115) | Correct PNAS DOI is 10.1073/pnas.1715368115 (the finding had it right) | G3 V11 |

## Judgement calls

1. **Two extra categories were added** (`treatment-effectiveness`, `scientific-integrity`) because
   the lanes used them for measured clinical effects and preclinical reproducibility, which are
   neither allegations nor misconduct. Documented in `METHODOLOGY.md`.
2. **`deliberate-suppression` is unused.** No finding met the bar. Saying so is the finding.
3. **Duplicate findings across lanes were kept, not merged** (e.g. bevacizumab in breast cancer
   appears in B2, C1 and C2 from different angles). Each has its own source URL; the report cites
   the strongest id per fact.
4. **9 trials with empty `published_doi`** carry a `note` explaining why; the test suite requires
   one or the other.
5. **B1's 13,086-row registry sweep is committed gzipped as `data/registry_all.csv.gz`** so the
   headline count is auditable without shipping the 3 MB CSV; the 5.7 MB raw JSON sample and the
   G1 verification pull are excluded.

## What a critic would say, and the answer

- *"65.9% missing" includes exempt trials.* True and stated in the report and the verification
  note; the claim is about the registry record, not legal violation per trial. U2 in the unresolved
  list.
- *"You took the numbers from trial abstracts, not full texts."* True for several trials; the
  verification lanes read abstracts and metadata, and the figures quoted are the abstract-level
  primary endpoints. Stated as a limitation.
- *"You found no suppression because you looked for documents that don't exist by definition."*
  The test applied was: named claim, named record, check. Four claims were tested and one
  (`B1-LTR-008`) remains UNRESOLVED with the gap stated. Absence of evidence is reported as
  absence, not as proof of a cover-up or of good faith.
