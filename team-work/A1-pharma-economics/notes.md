# Lane A1 — Notes: dead ends, blocks, what I could not verify, next questions

## What worked (and how, for reuse)
- **SEC full-text route for drug-level revenue:** download the 10-K's primary `.htm` from `https://www.sec.gov/Archives/edgar/data/<CIK>/<accession-nodashes>/<doc>`, strip tags with a regex + whitespace collapse, then search the product table. Drug revenue is NOT in XBRL — it is only in the MD&A/product-table text. Files are 3–5 MB HTML, ~500–770 KB of text after stripping; grep by "DrugName $" plus a `\d,\d` sanity check, and skip the first ~200 KB (the XBRL context header causes false matches).
- **SEC XBRL for company-level lines:** `https://data.sec.gov/api/xbrl/companyconcept/CIK##########/us-gaap/<Tag>.json` gives exact values with accession numbers. `us-gaap:Revenues`, `ResearchAndDevelopmentExpense`, `SellingGeneralAndAdministrativeExpense`, `PaymentsForRepurchaseOfCommonStock` all present for Merck and BMS.
- **FDA Orange Book:** `https://www.fda.gov/media/76860/download` is a 1.1 MB zip containing `patent.txt` (22,833 rows), `products.txt` (49,166 rows), `exclusivity.txt`, **tilde-delimited**. Join patent→product on `Appl_Type`+`Appl_No`+`Product_No` to count listed patents per product.
- **CMS Part B:** `data.cms.gov/data.json` → search titles for "Part B Spending by Drug" → dataset `76a714ad-3a2c-43ac-b76d-9dadf8f7d890`. The "CSV" distribution under that dataset is the **wide multi-year file including a column `Avg_DY24_ASP_Price`** (average sales price per billing unit). 319 KB, fully downloadable.

## Dead ends / blocks (exact)
- **Pfizer R&D tag 404:** `us-gaap/ResearchAndDevelopmentExpense.json` → HTTP 404 for CIK 78003; Pfizer also has no `RevenueFromContractWithCustomerExcludingAssessedTax` or `PaymentsToAcquireProductiveAssets` under that namespace. Pfizer's R&D ($10,822m) and buyback ($0) figures were taken from 10-K text instead. `PaymentsForRepurchaseOfCommonStock` exists and is 0 for 2024.
- **Merck "composition of matter" search:** 0 matches in the FY2024 10-K text. The patent paragraph is a year-only table (no patent numbers), so the exact US composition-of-matter patent number and expiry date (beyond "December 2028") cannot be obtained from the 10-K.
- **Launch-price literature blocked:** PMC XML for PMC12082482 (Dusetzina, JAMA 2025) returned an 11 KB stub: "The publisher of this article does not allow downloading of the full text in XML form." The PMC HTML render returned 14,792 bytes with no extractable figures; the JAMA site is paywalled. Same for Shanmugam 2026 (PMC13628385). **No median launch price is quoted anywhere in this lane's outputs.**
- **Orange Book does not contain oncologic biologics.** Searching products.txt for pembrolizumab, nivolumab, atezolizumab, durvalumab → 0 rows. This is not a fetch failure; it is the Hatch-Waxman/BPCIA boundary. Any project claim of the form "X patents listed for Keytruda" must come from litigation dockets or the Purple Book, not the Orange Book.
- **Merck–Acceleron:** 0 occurrences of "Acceleron" in Merck's FY2024 10-K, so that deal could not be sourced from the filing I read; the FY2021 10-K (filed Feb 2022) is the record.
- **AstraZeneca:** not a 10-K filer; Form 20-F used (CIK 901832). Its 20-F is 14 MB and its product table is split across segments, so row sums must be checked (FY2023 Tagrisso column sums to the previously reported $5,799m, which validated the extraction).
- **CMS Part B API filtering:** the `data-api` endpoint returns the wide file only; no working server-side filter for brand name was found, so the whole 319 KB CSV was downloaded and filtered locally. Acceptable at this size; for the quarterly file expect larger.

## What I could NOT verify
1. **Median annual launch price of new oncology drugs** — no retrievable primary or peer-reviewed number (see above). UNRESOLVED, finding A1-PHARMA-011.
2. **Tagrisso/Enhertu global revenue** as a single figure — split across AstraZeneca and Daiichi Sankyo; Daiichi Sankyo is not an SEC filer and its annual report was not read.
3. **Merck–Acceleron deal value** ($11.5bn widely reported) — no primary record fetched in this lane, deliberately not asserted.
4. **Two candidate "commercial incentives shaped a decision" cases** — the April 2021 accelerated-approval indication withdrawals after failed confirmatory trials, and the 2011 withdrawal of Avastin's breast-cancer indication — were not verified against FDA primary documents, so they are not asserted in the report. This is the largest remaining gap in §6.
5. **Keytruda's patent count and its US composition-of-matter patent number** — not obtainable from the 10-K or the Orange Book; would need Orange Book-adjacent litigation records (e.g. BPCIA patent-dance exchanges in Merck v. Biocon/Samsung Bioepis dockets) or the Purple Book for biosimilar entry dates.
6. **Post-2024 drug-level revenue for J&J, AbbVie, Pfizer, AstraZeneca** — FY2025 10-K/20-F exist (filed Feb 2026) but only Merck's and BMS's FY2025 filings were parsed.

## Next 3 questions (highest value first)
1. **Did the IRA price and the Dec-2028 patent expiry change Merck's late-stage trial mix?** Compare Keytruda subcutaneous (Keytruda Qlex, $40m in FY2025) and perioperative/earlier-line trial starts in ClinicalTrials.gov before vs after 2022 — a testable "commercial incentive shaped research design" case using registry records alone.
2. **Are the Imbruvica patents (97–106 listed, to 2033–2036) actually doing work?** Pull the IPR/ANDJ litigation status via Orange Book exclusivity codes and Patent Trial and Appeal Board records; the question is whether the later-listed patents were ever litigated or invalidated. That distinguishes a thicket that blocks entry from one that is decorative.
3. **Did the two "summit deal" acquisitions buy research or buy tax/earnings effect?** Compare Pfizer's $19.9bn IPR&D allocation with the subsequent write-downs/impairments (Pfizer discloses $3.3bn impairments in 2024) and Seagen pipeline approvals by 2026 — the question is whether acquired pipelines were advanced or shelved.

## Cross-lane handoffs (do not duplicate)
- **A2** owns physician payments: the Open Payments data would sit beside A1-PHARMA-002 (marketing/SG&A vs R&D) and could test whether the larger SG&A line at Pfizer is largely promotion.
- **C2** owns cost of development: A1-PHARMA-009's $19.9bn IPR&D allocation is the market's price for pipeline, which is a useful upper bound against which R&D-cost-per-approval estimates should be compared.
- **F1** owns government funding: the CMS Part B figures in A1-PHARMA-008 are also the federal payer's exposure — coordinate so the same dollar is not counted twice as "public funding of research" and "public spending on drugs".
