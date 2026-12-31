# Lane B1 — Notes, dead ends, unverified

## What was actually done

- Full download of the ClinicalTrials.gov v2 result set for `query.cond=cancer` + `filter.overallStatus=COMPLETED` + `filter.advanced=AREA[StudyType]INTERVENTIONAL AND AREA[PrimaryCompletionDate]RANGE[2016-01-01,2021-12-31]`. 14 pages, 13,086 studies, saved as `registry_all.csv` / `registry_sample.json`; script `fetch_registry.py` reproduces it. `countTotal` matched the paged row count exactly.
- Cross-check: `AREA[HasResults]true` in the same filter returns 4,466, identical to the page-by-page count.
- All statistics (percentages, median/IQR, sponsor-class and phase splits, named-sponsor subset) were computed in Python over the downloaded rows, never by hand.

## Dead ends / blocked

- `filter.hasResults` is **not** a v2 parameter — API returns "`filter.hasResults` is unknown parameter". Use `filter.advanced=...AREA[HasResults]true` instead. The brief's note that v2 has no results filter is right for the top-level parameter, but the advanced AREA filter does work (verified).
- `https://www.fda.gov/science-research/clinical-trials-and-human-subject-protection/clinicaltrialsgov-compliance` → HTTP 404. Superseded by the Notices of Noncompliance page.
- Could not parse the FDA notice-letter PDFs: no `pypdf` in the environment (pdftotext is available but I did not map each PDF link to its sponsor). The registry's own `fdaaa801Violation` annotation for NCT03099499 gives the same information in machine-readable form, so this was dropped rather than chased.
- Mapping FDA's 18 media links on the notice page to the 11 table rows was not attempted — the table itself carries the names, dates and NCT numbers.
- `NCT02326454` (Light Sciences Oncology, the other oncology-looking FDA notice) is **benign prostatic hyperplasia**, not cancer — excluded from the cancer examples.

## What could NOT be verified

1. **A documented case of a sponsor refusing to publish.** No primary record (court filing, regulator letter, sponsor statement) was found. The evidence points the other way: three of six long-overdue industry trials had journal publications while their registry records stayed blank. The task's assumption — that a mid-sized sponsor can be shown to have withheld publication — is not supported by what I could fetch. Status UNRESOLVED; do not name anyone on this basis.
2. **Applicability of each example trial.** §11.22 requires the drug to be FDA-regulated and a U.S. site (or U.S. export / IND). I verified interventional, phase ≥2, drug/biological, and U.S. site counts from the registry, but the registry does not expose the IND number, so applicability is an inference. NCT01186991 is phase 2, not phase 3.
3. **Whether any civil money penalty has ever been imposed.** Supported only by a 2024 advocacy petition and university training slides plus the absence of a penalty listing on FDA's page. No FDA statement located either way. Grade SUPPORTED/MEDIUM.
4. **Good-cause extensions and certification delays.** Not queried. Some of the 538-day median gap will be lawful delay, and the registry fields I pulled do not show extension grants. This is the main caveat on the timeliness finding.
5. **Outcome direction.** Not tested whether negative-result trials post less often than positive ones. That is the obvious next question and would connect this lane to the "unfavourable trials go unpublished" premise properly.
6. **Whether the 4,466 "with results" entries are complete.** `hasResults` says a results section exists; it does not say all pre-specified outcomes are reported. Left to Team B2 (selective outcome reporting), deliberately.

## Caveats to keep attached to every number

- Registry status COMPLETED means the trial ended, **not** that a result exists — and `hasResults=false` means no structured results section, **not** that no result exists.
- Phase 1 drug/biological trials and trials with no U.S. site are exempt under 42 CFR 11.22. The registry query cannot distinguish applicable from non-applicable trials, so 65.9% is an upper bound on non-compliance.
- `query.cond=cancer` is free-text; it pulls in some studies that only touch cancer incidentally (e.g. NCT03045406, an antithrombotic trial in cancer patients).
- Never convert absence of a results post into an accusation. The correct label for the bulk of this is `structural-fact`: a compliance gap in a mandatory reporting system with almost no enforcement.

## Method notes for reuse

- API v2 field names that work: `PrimaryCompletionDateType`, `ResultsFirstPostDateType`, `LeadSponsorClass`; asking for the `*Type` field makes the full date struct appear. `LeadSponsorClass` has **no** ACADEMIC value — universities come back as `OTHER`, which is why any industry-vs-academic comparison needs a name-based subset.
- `fdaaa801Violation` is queryable: `AREA[FDAAA801Violation]true` → 11 studies registry-wide. The annotation lives at `annotationSection.annotationModule.violationAnnotation.violationEvents`.
- Registry-wide FDAAA 801 violation flags (11) exactly equal the rows on FDA's Notice of Noncompliance table (11). Two independent records, same total — useful for any enforcement claim.

## Next three questions

1. Do the 8,620 non-posters differ by outcome direction (does a null result predict non-posting)? Requires linking to publications, or using published meta-research.
2. Are the same products' results available in FDA review documents (drugs@FDA) even when the registry entry is empty? That would give a second channel and quantify the real-world information loss.
3. Does the 11% on-time rate differ between industry-sponsored and NIH-sponsored trials, and did it improve after the 2017 Final Rule took effect (compare PCD 2016 vs 2021 cohorts)?
