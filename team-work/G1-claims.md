# Claims to verify — G1 (clinical trial transparency)

Read `00_VERIFY_BRIEF.md` first. Verify these four claims from primary records, independently.

## V1 — B1-LTR-001: 65.9% of completed cancer trials have no results posted
Claim: "Of 13,086 completed interventional cancer trials with a primary completion date in
2016–2021 on ClinicalTrials.gov, 8,620 (65.9%) have no results posted."
Where the claim came from: `team-work/B1-trial-reporting/report.md` and `registry_all.csv`
(the lane's sweep output — you may inspect the CSV to see their query, but re-run a check yourself).
How to test: ClinicalTrials.gov v2 API. Try
`https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA[PrimaryCompletionDate]RANGE[2016-01-01,2021-12-31]&countTotal=true&pageSize=1`
and also the aggregate counts endpoint if available
(`https://clinicaltrials.gov/api/v2/stats/size?query.cond=cancer&filter.overallStatus=COMPLETED`).
Then sample 30 such trials and check `hasResults` in each JSON. You do not need to reproduce
13,086 exactly — check whether the order of magnitude, the denominator and the percentage are
consistent with an independent count, and whether the claim's implied comparison (65.9% missing)
survives a reasonable re-cut. Report what your own count gives.

## V2 — B1-LTR-003: median 538 days, 11% met the deadline
Claim: "Among completed cancer trials that did post results, the median gap from primary
completion to results first posted was 538 days, and only 11.0% posted within the one-year
deadline." Check against the lane's `registry_all.csv` if it has those fields, and against a
fresh sample of at least 20 posted-results trials (compute the gap yourself).

## V3 — B1-LTR-005: FDA has issued 11 notices of noncompliance, ever
Claim: "Federal enforcement of clinical trial results reporting has produced 11 FDA notices of
noncompliance in the programme's history, and no civil monetary penalty on the public record."
Test: the ClinicalTrials.gov API exposes an `fdaaa801Violation` field on study records —
`https://clinicaltrials.gov/api/v2/studies?filter.advanced=AREA[Fdaaa801Violation]true&countTotal=true&pageSize=5`
(or the documented equivalent). Also find the FDA page on FDAAA 801 failures / notices of
noncompliance and the statutory basis (42 CFR Part 11) and confirm whether a penalty has ever
been imposed. Check whether the number 11 matches current data.

## V4 — B2-LTR-003: 19.2% of 755 phase 3 oncology RCTs had a primary endpoint change
Claim from Florez et al. 2023, JAMA Network Open: "Across 755 phase 3 oncology randomised trials,
19.2% had a primary endpoint change detectable by at least one method, 70.3% of them undisclosed."
Test: find the paper (DOI in `team-work/B2-outcome-switching/sources.md`), read its abstract on
PubMed or the journal page, and check the numbers and the exact wording (three methods? which?).
Also confirm the journal, year, and whether any correction was issued.

## V5 — B2-LTR-008: bevacizumab breast-cancer withdrawal, 18 November 2011
Claim: "FDA withdrew the breast cancer indication for bevacizumab on 18 November 2011 because the
two confirmatory trials (AVADO, RIBBON1) showed only small progression-free survival gains with
no overall survival gain."
Test: find the FDA document (Federal Register notice 77 FR 11554 was cited; also the FDA press
release / Commissioner's statement of 18 Nov 2011). Confirm the date, the trials, and the exact
FDA reasoning (the Hamburg statement). Record the citation and any discrepancy.
