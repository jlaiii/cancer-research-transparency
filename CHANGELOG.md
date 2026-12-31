# Change log

Format: date — what changed — old value → new value — why.

## 2026-12-31

- **Correction (verification lane G3, V10):** Wouters 2020 median capitalised R&D cost
  $985.3m → **$1,141.7m** (mean $1,559.1m), 63 of 355 approvals. JAMA issued a correction on
  20 Sep 2022 (phase 2 success rate 35.1%→21.0%); PubMed still serves the pre-correction abstract.
  `C2-002`.
- **Correction (G3, V10):** DiMasi 2016 "$1,163m median out-of-pocket" → **$1,163m is the mean
  time (capital) cost**; the paper reports mean out-of-pocket $1,395m. There is no such median.
  `C2-001`.
- **Correction (G5, V22):** genome-targeted benefit estimate attributed to "Haslam & Prasad" →
  **Marquart, Chen & Prasad (JAMA Oncology 2018)**; the checkpoint paper is **Haslam & Prasad
  (JAMA Network Open 2019)**. Both are model estimates from label response rates. `C1-LTR-009/010`,
  `C3-LTR-005`.
- **Correction (G1, V2):** "median 538 days, 11.0% within one year" → holds on the **3,651-trial
  day-precision subset**; all 4,466 results-posted trials give ~555 days and 11.3%. `B1-LTR-003`.
- **Correction (own re-check, after G4 V16):** a lane count of "at least nine 2024 PubMed-indexed
  retraction notices" naming the four Dana-Farber researchers → **not reproducible** (two
  independent PubMed queries returned 0); notice existence itself re-confirmed (Science DOI
  10.1126/science.adp1104; Leukemia PMID 39438590). `D1-FRAUD-003`.
- **Precision (G2, V7):** Keytruda US compound patent to December 2028 → **plus two further patents
  in the same family to May/November 2029**.
- **Precision (G4, V19):** "consulting payments grew 13.7% a year" → **total value of consulting
  payments** grew 13.7% a year (2.8% of payment volume, 31.1% of value).
- **Precision (G2, V9):** NCI's share of NIH 14.9%/15.0% uses NIH's total row including ARPA-H;
  excluding ARPA-H the share is 15.4%/15.5%. FY2025 NCI is a carried-forward FY2024 level (P.L. 119-4).
- **Scope (G3, V11):** a DOI in the verification request was wrong (10.1073/pnas.1718850115);
  the finding's own DOI 10.1073/pnas.1715368115 is correct. Conti & David is a policy commentary
  on "pay twice", not a technical critique of the method.
- **Added:** plain-language front page (`index.html`, `dashboard.json`, `reports/findings.json`),
  `PLAIN_SUMMARY.md`, `reports/source-index.csv`, CI workflow.
- **Initial publication:** 104 findings, 185 sources, 19 trials re-fetched, 60 DOIs verified.
