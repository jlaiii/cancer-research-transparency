# G2 verification — company economics, pricing data, public funding

Verifier: Team G, Lane G2 (independent; claims gathered by another lane). Accessed 2026-12-31.
Summary: 4 VERIFIED, 0 PARTIALLY-VERIFIED, 0 NOT-VERIFIED, 0 CONTRADICTED. All four numbers
recomputed from primary records; every one reproduced. Corrections below are scope/precision
qualifications, not numeric errors.

---

### V6 — A1-PHARMA-001: Keytruda revenue
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: Merck & Co. (CIK 0000310158) FY2025 10-K, accession 0000310158-26-000063, filed 2026-02-24, https://www.sec.gov/Archives/edgar/data/310158/000031015826000063/mrk-20251231.htm ; FY2024 10-K, accession 0001628280-25-007732, filed 2025-02-25, https://www.sec.gov/Archives/edgar/data/310158/000162828025007732/mrk-20241231.htm (accessed 2026-12-31)
- what the record says: Consolidated Statement of Income — "Sales $ 65,011 $ 64,168 $ 60,115" (2025, 2024, 2023). Top-products table — "Total Sales $ 65,011 $ 64,168 $ 60,115 … Keytruda/Keytruda Qlex 31,680 29,482 25,011". Product table (p.131) — "Keytruda $ 18,829 $ 12,812 $ 31,641 | $ 17,872 $ 11,610 $ 29,482" (U.S. | Int'l | Total, 2025 and 2024). FY2024 10-K independently shows "Keytruda 29,482" and "Total Sales $ 64,168".
- what is wrong or overstated in the claim: nothing material. Two labels to fix: (a) Merck's line item is "Sales", not "total revenues" (there is no separate revenue line outside it; SEC XBRL tag Revenues); (b) FY2025 is presented as the brand family "Keytruda/Keytruda Qlex" = $31,680M because the new subcutaneous Keytruda Qlex added $40M; $31,641M is Keytruda alone, which is what the claim says. Recompute: 29,482/64,168 = 45.94% (claim 45.9%); 31,641/65,011 = 48.67% (claim 48.7%); family basis 31,680/65,011 = 48.73%.
- corrections / updates found: none. FY2024 comparative unchanged in the FY2025 10-K (no restatement); FY2025 figures are audited 10-K numbers, not 8-K preliminaries.
- alternative explanation: reported vs ex-FX growth both disclosed in MD&A; the Qlex split ($40M) is immaterial to the conclusion.
- suggested corrected claim text: "Merck's audited 10-K reports Keytruda sales of $29,482 million of $64,168 million total sales in FY2024 (45.9%) and $31,641 million of $65,011 million in FY2025 (48.7%); the FY2025 brand family including subcutaneous Keytruda Qlex was $31,680 million (48.7%)."

---

### V7 — A1-PHARMA-005: Keytruda patent expiry and Orange Book
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: Merck FY2025 10-K (as above); FDA Orange Book data files https://www.fda.gov/media/76860/download?attachment (products.txt / patent.txt / exclusivity.txt); openFDA https://api.fda.gov/drug/drugsfda.json?search=products.brand_name:%22KEYTRUDA%22 (accessed 2026-12-31)
- what the record says: patent table — "Keytruda 2028 (10) | 2031 | 2032-2033 | 2028" (U.S. | EU | Japan | China); narrative — "biosimilar competition could begin in December 2028 when the primary compound patent expires. The Company also expects to lose market exclusivity in Europe for Keytruda in 2031 following compound patent expiration"; footnote (10) — "The compound patent family contains two additional patents that expire in 2029 due to patent term adjustment … the Company expects that they will be the subject of litigation."
  Orange Book: 49,166 product rows, 22,832 patent rows, 2,479 exclusivity rows; zero case-insensitive matches for pembrolizumab, nivolumab, atezolizumab, durvalumab, or Keytruda/Opdivo/Tecentriq/Imfinzi. openFDA: KEYTRUDA = BLA125514, KEYTRUDA QLEX = BLA761467, "patents": [].
- what is wrong or overstated in the claim: the facts are right; two qualifications the filing carries: (1) Dec 2028 is the primary compound patent expiry and the earliest expected biosimilar entry — two further patents in the same compound family run to May and Nov 2029 (patent term adjustment) and Merck says they may add protection subject to litigation, so Dec 2028 is not the end of all patent protection; (2) Keytruda is absent from the Orange Book entirely (no product row), not merely missing patent rows — that is true of every BLA/PHSA-licensed biologic. Structural basis: 21 CFR 314.53 requires patent listing with an NDA under FD&C Act 505(b); BLAs are licensed under PHS Act 351 and listed in the Purple Book; patent disputes run through the BPCIA "patent dance".
- corrections / updates found: none.
- alternative explanation: zero Orange Book rows for these four mAbs is structural, not a Merck-specific finding, and cannot be used either to prove or disprove a "patent thicket" argument; the appropriate record for biologics is the Purple Book plus the BPCIA litigation record.
- suggested corrected claim text: "Merck's FY2025 10-K states Keytruda's U.S. primary compound patent expires in 2028 (biosimilar competition possible from December 2028; EU exclusivity to 2031), with two further patents in the same compound family running to May/November 2029. As a BLA-licensed biologic (BLA125514) Keytruda does not appear in the FDA Orange Book at all; the Orange Book has zero rows for pembrolizumab, nivolumab, atezolizumab or durvalumab."

---

### V8 — A1-PHARMA-008: CMS Part B spending on Keytruda
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: CMS "Medicare Part B Spending by Drug : 2024-01-01", dataset 76a714ad-3a2c-43ac-b76d-9dadf8f7d890, https://data.cms.gov/data-api/v1/dataset/76a714ad-3a2c-43ac-b76d-9dadf8f7d890/data?filter%5BHCPCS_Cd%5D=J9271 (catalog modified 2026-06-25; accessed 2026-12-31)
- what the record says: J9271 "Injection, pembrolizumab, 1 mg", Brnd_Name Keytruda — Tot_Spndng_2024 = 5,988,521,233; Tot_Benes_2024 = 75,361; Avg_DY24_ASP_Price = 56.97775; Avg_Spndng_Per_Dsg_Unt_2024 = 55.71920754; Tot_Dsg_Unts_2024 = 107,476,784. J9144 Darzalex Faspro = 2,530,411,475. J9299 Opdivo = 1,933,800,338.
- what is wrong or overstated in the claim: nothing on the numbers. As-recorded scope notes: $56.98 is CMS's published 2024 ASP per billing unit (1 mg), distinct from realized spending per mg in the same file ($55.72, ~2.2% lower); spending is gross (Medicare payment + beneficiary liability), not net of rebates; the dataset is built on Part B fee-for-service claims, so Medicare Advantage Part B use is excluded; 75,361 is beneficiaries with ≥1 claim, not unique patients.
- corrections / updates found: none. Same file: 2023 = $5,433,584,763 / 71,411 beneficiaries / ASP $53.95, i.e. +10.2% YoY — the trend the claim implies.
- alternative explanation: gross Part B spend = price × volume; the file's Avg_Spndng_Per_Clm_2024 $13,137 and $79,464 per beneficiary show the per-patient cost driver. J9271 is the largest line in the 799-row file; Darzalex Faspro and Opdivo are second and third.
- suggested corrected claim text: "CMS's Medicare Part B Spending by Drug dataset (2024) reports $5.989 billion of gross Part B fee-for-service spending on Keytruda (HCPCS J9271) for 75,361 beneficiaries, with a published 2024 ASP of $56.98 per mg; Darzalex Faspro (J9144) $2.530 billion and Opdivo (J9299) $1.934 billion."

---

### V9 — F1-PUB-001: NCI and NIH appropriations
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: NIH Office of Budget, "Supplementary Appropriation Data Table for History of Congressional Appropriations, Fiscal Years 2020–2026", https://officeofbudget.od.nih.gov/pdfs/FY27/Approp%20History%20by%20IC%20FY%202020%20-%20FY%202026_final.pdf ; NCI "Budget and Appropriations" https://www.cancer.gov/about-nci/budget (accessed 2026-12-31). (officeofbudget.od.nih.gov HTML page is Cloudflare-blocked from this box; the PDF above was retrievable.)
- what the record says: FY2025 NCI 7,224,159 and TOTAL 48,499,808 ($000); FY2026 NCI 7,352,159 and TOTAL 48,993,100 ($000). Footnote 8 — "Discretionary resources of nearly $47.0 billion received under the Full-Year Continuing Appropriations and Extensions Act, 2025 (P.L. 119-4)"; footnote 9 — "Discretionary resources of nearly $47.4 billion received under the Consolidated Appropriations Act, 2026 (P.L. 119-75)". NCI page — "provides NCI with a total appropriation of $7.35 billion, an increase of $128 million compared to the FY25 enacted level" (7,352.159 − 7,224.159 = 128.0).
- what is wrong or overstated in the claim: arithmetic is right (7,224.159/48,499.808 = 14.90%; 7,352.159/48,993.100 = 15.01%) and both figures are enacted, not requested. Two implicit scope points: (1) the NIH TOTAL used as denominator includes $1.5bn ARPA-H and $350m Buildings & Facilities — NIH-proper program funding was $46,999.8m (FY2025) and $47,493.1m (FY2026), giving NCI shares of 15.4% and 15.5%; (2) FY2025's NCI figure is identical to FY2024's because FY2025 was funded by a full-year continuing resolution (P.L. 119-4), so neither FY2025 line is a freshly enacted FY2025 level. Both cited public laws are correct and enacted.
- corrections / updates found: NCI's web page attributes the 2026 act to "H.R. 1748", whereas Congress.gov and the NIH table give P.L. 119-75 = H.R. 7148; no effect on the numbers.
- alternative explanation: any "share of NIH" statistic moves with whether ARPA-H and B&F sit in the denominator; both numerator and denominator here are budget authority (appropriations), not outlays; no COVID supplementals distort these two years.
- suggested corrected claim text: "NCI's enacted appropriation was $7.224 billion in FY2025 (a full-year continuing resolution at the FY2024 level, P.L. 119-4) and $7.352 billion in FY2026 (P.L. 119-75) — 14.9% and 15.0% of the $48.500 billion and $48.993 billion NIH totals in NIH's appropriations history table (totals that include $1.5 billion ARPA-H and $350 million Buildings & Facilities; excluding ARPA-H, NCI is 15.4% and 15.5% of NIH-proper)."
