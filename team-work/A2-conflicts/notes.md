# Lane A2 — Notes, Dead Ends, and Open Questions

## What went well
- PubMed E-utilities and Crossref-style DOI lookups gave clean abstracts for every peer-reviewed anchor. All eight findings have a fetched URL and an exact quote or number.
- The Cochrane review abstract contained the full effect estimates, so no reliance on secondary summaries.
- ProPublica/NYT articles were directly fetchable and contained the $3.5m / nine-company / 60% figures verbatim; AP provided independent corroboration of the resignation.
- The ICMJE disclosure form (.docx) was downloadable and text-extractable, giving the exact 13 categories and 36-month rule.

## Corrections to premises in the task brief
- The brief's suggested question 1 refers to an "odds ratio" from the Cochrane review (Lundh et al.). The 2017 review pools **risk ratios (RR)**, not odds ratios: RR 1.27 for favourable efficacy results and RR 1.34 for favourable conclusions. Earlier (2012) versions and some secondary summaries have used odds ratios; the current version does not. Reported as found.
- "The single best evidence synthesis" is a judgement; it is the most-cited Cochrane review on the question, but it is not the only meta-analysis. A 2018 *Intensive Care Medicine* systematic review (PMID 30132025) covers similar ground with a different team; not independently checked in this lane.

## Dead ends / blocked fetches
- `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7774046/fullTextXML` returned a 150-byte stub, not full text.
- NCBI `efetch db=pmc` for PMC7774046 (Tarras) and PMC5241893 (Marshall) returned only the publisher-stamped abstract/preview because the full text is not open access. I could not extract the full category-level dollar tables (e.g. exact consulting vs food totals for oncologists). The "top payment categories" statement therefore relies on the abstract-level findings (consulting growth 13.7%/yr; advisory boards/consulting 19.9% of NCCN episodes; "most of which were consulting fees" in the 2024 ODAC speaker study) rather than a single national category table.
- `https://data.cms.gov/data.json` (3,593 datasets) contains **no** Open Payments dataset — the Open Payments data portal is `openpaymentsdata.cms.gov` and its bulk files are large. I did not bulk-download; the lane relies on peer-reviewed analyses of the CMS data, which the brief explicitly permits.
- One PubMed E-utilities call returned `API rate limit exceeded` (count 4, limit 3); retried after a pause and succeeded.
- ProPublica quote for "$3 million Genentech/Seragon" appeared in the search snippet but I did not re-locate that sentence in the fetched excerpt; not used in findings, to avoid quoting from a snippet.
- The Debevoise & Plimpton report itself is not public; its findings are reported through ProPublica/NYT from a staff-meeting recording and are described on the record by the law firm's co-chair. I treated MSK's external review as reported, not as a primary document.
- The `new_tab`/browser tools were not needed; no JS-only pages blocked the lane.

## What could NOT be verified
- The exact number and dollar total of oncologists' payments by category for the most recent Open Payments years (2021-2024) — no peer-reviewed source retrieved for those years and no CMS API aggregate queried.
- Whether any NCCN recommendation changed because of a panelist's conflict; no causal study found.
- Whether Baselga's omissions changed the interpretation of any specific paper; no such finding in the record.
- The Tibau ODAC null result's robustness: it is a single retrospective transcript analysis; I did not find a replication covering 2015-2024.
- Independent replication of the Mesiti disclosure-concordance figures.

## Next 3 questions for the team
1. Use the Open Payments dataset at `openpaymentsdata.cms.gov` (or its API, if available) to produce a 2021-2024 oncology specialty aggregate with payment-category splits, and compare with the 2014-2019 Tarras baseline — does the shift to consulting continue?
2. Locate the full text of the 2019 Debevoise & Plimpton review (or MSK board minutes/IRS filings) to confirm the "serious noncompliance" language and whether any specific research or guideline decision was implicated.
3. Has any study tested whether NCCN recommendations changed after panelist turnover or after the 2020 policy changes — i.e. moves from prevalence to effect on guideline content?

## Citation hygiene
- [S1]-[S20] in `report.md` map directly to `sources.md`.
- All eight findings in `findings.json` use exactly the twelve required keys.
- No named individual is accused of a crime; Baselga is described as a documented conflict-of-interest/disclosure case resolved by resignation and an institutional review, with no finding of fraud.
