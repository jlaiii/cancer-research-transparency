# E1 notes — dead ends, blocked fetches, limits, next questions

## Blocked or partial fetches (recorded per brief)
- **fda.gov Warning Letter URL now 404.** `https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/...-12032013` returned HTTP 404 (both the sponsor and the clinical-investigator slug). The 2013 letter text was retrieved from an archived PDF copy hosted by circare.org (S10), which is a copy of FDA letter 13-HFD-45-11-05 and is corroborated by the company's own SEC 10-K (S8). A second 2013 letter to Burzynski as clinical investigator (Ref 13-HFD-45-11-04) was seen in search results but not fetched in full.
- **NCBI Bookshelf PDQ page** (`ncbi.nlm.nih.gov/books/NBK65872/`) returned a reCAPTCHA interstitial, not the summary. Retrieved the NCI-hosted version on cancer.gov instead (S9).
- **CourtListener direct curl** returned HTTP 202 with 0 bytes (bot protection). Full opinion text obtained via the web-extraction tool; the web-search snippet and the retrieved text agree on the operative holding.
- **supremecourt.gov PDF path for Myriad** (`/opinions/12pdf/12-398_1b7d.pdf`) returned 404. Retrieved the official opinion XML (S20) instead, which contains the syllabus.
- **Crossref lookup** for 10.1056/NEJM198201283060403 returned non-JSON (likely transient); the DOI was confirmed from the PubMed record instead (S13).
- **NIH RePORTER v2** accepted the `agencies`/`ic_codes` criteria and returned `meta.total`, but `include_fields` returned null ProjectNum/FiscalYear, so only aggregate counts — not award amounts or paylines — were obtained. Counts may include sub-projects; treat as "projects" not "competing grants".
- **PubMed E-utilities** hit a rate limit once (3 req/s) when looped; slowed to 1.2 s spacing.

## Things we could not verify
- **"Cannabis cures cancer"** and similar variants (sodium bicarbonate, "alkaline diet", GcMAF, "repurposed drug" memes): not tested — no primary record fetched, so no finding. Only Laetrile and DCA were tested as named claims.
- **Price/volume effects after Myriad**: no source fetched on BRCA testing prices post-2013; deliberately not claimed.
- **The 1991 NCI "best case series" review** (7 patients): found only in secondary/advocacy descriptions (and a JNCI 1992 citation by Hawkins & Friedman) without fetching the JNCI item, so the report notes it as the counter-argument but does not treat it as an established finding.
- **The 2017 Texas Medical Board sanction** (reportedly $40,000 fine, probation, ~130 violations) appears only in Wikipedia and news snippets; the Board order itself was not fetched, so it is not used.
- **The Fifth Circuit 1994 insurance case** (referenced as No. 93-2071) was not fetched; the Wikipedia claim of a fraud affirmance is not used as evidence.
- **2013 NCI-specific grant losses**: NCI-level statements of lost awards not fetched; the NCI-level figure used is the RePORTER project count (S18), which is a count of records, not of competing awards.
- **Whether Bayer's funding of CAPP2 created a conflict**: no analysis located; the trial is public/charity funded and aspirin is off-patent, so we treated it as low risk but noted the Bayer line verbatim.
- **RTOG 0825 primary paper** not fetched; used the peer-reviewed review (S5) for the claim that it too was OS-negative.

## Judgment calls
- **Labels.** Aspirin/CAPP2 → `structural-fact` (public-funding gap), not suppression. Failed phase IIIs → `failed-treatment`. Burzynski efficacy claim → `unsupported-conspiracy` + `DISPROVEN`; the 2013 FDA Warning Letter separately → `documented-misconduct` because a regulator's letter is the primary record (no criminal finding located). Court/board order → `structural-fact`.
- **Finding count** is 12 rather than the 4–8 target, because question 2 alone requires three separate phase II→III pairs and the Burzynski record splits cleanly into efficacy claim, FDA enforcement and court record. Each is separately sourced.
- **No finding was labelled `deliberate-suppression`**: no primary record of deliberate withholding of an effective treatment was found in any of the six areas.

## Next 3 questions (for follow-on lanes)
1. Is there a documented instance of a company shelving a positive generic/off-patent oncology trial after an internal review (e.g. via SEC disclosures, litigation discovery, or Freedom of Information releases)? That is the case that would convert "commercial incentive gap" into a `commercial-decision` finding with a paper trail.
2. What did the 1991 NCI review of Burzynski's 7 "best case" patients actually conclude, in the JNCI primary text, and why did the NCI-sponsored phase II trials fail to accrue (only 9 patients in 4 years)? Accrual failure is an abandonment mechanism distinct from suppression.
3. Did the 2013 sequestration change NCI's funding of cooperative group trials or prevent specific approved-but-unfunded trials from starting? Payline data and NCI budget documents would test whether the aggregate loss translated into particular abandoned studies.
