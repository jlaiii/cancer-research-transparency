# Lane A1 — Pharmaceutical economics: oncology revenue, R&D, exclusivity, pricing, acquisitions

**Scope:** drug-level oncology revenue, R&D vs. shareholder returns, patent life and loss of exclusivity, US federal pricing, and acquisitions of cancer companies. Conflict-of-interest/payments (A2), cost of development (C2) and government funding (F1) are out of scope.

**Headline:** Oncology is now the single largest profit engine of the largest US drugmakers, and the filings say so in plain numbers. What the primary records do **not** show is the popular story that these firms starve research to fund buybacks — in FY2024 Merck, BMS and Pfizer all spent far more on R&D than on repurchases, and BMS and Pfizer bought back no stock at all. What the records *do* show is a different, better-documented pattern: the cash flow from one franchise (Keytruda) is being reinvested partly through very large acquisitions whose value is booked as in-process R&D, and the franchise itself is protected by exclusivity that the company predicts will end abruptly in December 2028.

---

## 1. Drug-level oncology revenue (SEC Form 10-K, FY2024; FY2025 where filed)

All figures are FY2024 (year ended 31 Dec 2024) product revenues in US$ millions, taken verbatim from the "Sales of the Company's products" / "Total Revenues by Product" tables in each FY2024 Form 10-K.

| Product (company) | FY2024 | FY2023 | US portion | FY2025 | Source |
|---|---|---|---|---|---|
| Keytruda (Merck) | **29,482** | 25,011 | 17,872 | **31,641** | [S1][S1b] |
| Opdivo (BMS) | **9,304** | 9,009 | 5,350 | **10,049** | [S2][S2b] |
| Darzalex (J&J) | **11,670** | 9,744 | 6,588 | not extracted | [S4] |
| Imbruvica (AbbVie) | **3,347** (US 2,448 + collaboration 899) | 3,596 | 2,448 | not extracted | [S5] |
| Ibrance (Pfizer) | **4,367** | 4,753 | 2,849 | not extracted | [S3] |
| Revlimid (BMS) | **5,773** | 6,097 | 4,999 | not extracted | [S2] |
| Tagrisso (AstraZeneca) | **6,580** | 5,799 | 2,763 | — | [S13] |
| Enhertu (AstraZeneca/Daiichi Sankyo) | **545** AZ product sales + 1,437 alliance/revenue share | 350 + 1,022 | — | — | [S13] |

Exact filing sentences (primary record):

- Merck 10-K: *"Keytruda $ 29,482 18 % 22 % $ 25,011 19 % 21 % $ 20,937"* and, in the product table, *"Keytruda $ 17,872 $ 11,610 $ 29,482"* [S1]. Keytruda alone was **45.9% of Merck's $64,168 million total revenue** in FY2024 and **48.7% of $65,011 million in FY2025** [S1][S1b][S6].
- BMS 10-K: *"Growth Portfolio Opdivo $ 9,304 $ 9,009 3 % U.S. 5,350 5,246 2 % Non-U.S. 3,954 3,763 5 %"*; *"Revlimid 5,773 6,097 (5) %"* [S2].
- J&J 2024 Annual Report/10-K: *"Total Oncology 20,781 17,661 17.7"*; *"DARZALEX … Worldwide 11,670 9,744 7,977 19.8 22.2"* [S4].
- AbbVie 10-K: *"Oncology Imbruvica United States $ 2,448 $ 2,665 $ 3,426 (8.1) % … Collaboration revenues 899 931 1,142 … Total $ 3,347 $ 3,596 $ 4,568"* [S5].
- Pfizer 10-K: *"Ibrance $4,367 Down 8% (operationally) U.S. $ 2,849 $ 3,151 (10)"* [S3].
- AstraZeneca Form 20-F FY2024 (AstraZeneca is not an SEC 10-K filer; it files 20-F): product table *"Tagrisso (osimertinib) … 2,763 2,276 2,007 3,817 3,523 3,437"* (FY2024 US 2,763 + rest of world 3,817 = **6,580**) [S13]; for Enhertu, *"Enhertu – 350 126 69 545"* (AZ product sales $545m in 2024) plus *"Alliance Revenue … Enhertu 1,437 1,022 523"* [S13]. **Caveat on Enhertu:** under the 2019 Daiichi Sankyo collaboration AstraZeneca books only part of global Enhertu revenue; the majority of worldwide sales sit on Daiichi Sankyo's (Japanese, non-SEC) income statement, so "Enhertu revenue" has no single filer-level figure. This is an attribution fact, not a data gap.

Note what the numbers do: Keytruda grew 17.9% in FY2024 and 7.3% in FY2025 — the growth rate is decelerating as the franchise approaches the exclusivity events in §3. Imbruvica (−6.9% FY2024, and $4,568m in FY2022 → $3,347m FY2024) and Ibrance (−8%) are already in decline from competition; Tagrisso grew to $6,580m. Enhertu is the only drug above whose "revenue" cannot be stated as a single number, because two companies share it.

## 2. R&D versus revenue, selling costs and buybacks

FY2024, from the FY2024 10-K income statements and cash-flow statements, cross-checked against the SEC XBRL company-concept API [S6][S7][S8]:

| | Merck | BMS | Pfizer |
|---|---|---|---|
| Revenue | 64,168 | 48,300 | 63,627 |
| R&D expense | **17,938 (28.0%)** | **11,159 (23.1%)** | **10,822 (17.0%)** |
| Selling/marketing (SG&A or SI&A line) | 10,816 (16.9%) | 8,414 (17.4%) | **14,730 (23.2%)** |
| Acquired IPR&D (one-time, from deals) | — | **13,400** (incl. 12,100 Karuna) | 108 |
| Share repurchases | 1,306 (2.0%) | **0** | **0** |

Three points, all from the filings:

1. **R&D exceeds buybacks at all three firms in FY2024** — by 13.7× at Merck, and infinitely at BMS and Pfizer, which repurchased no stock that year. Merck's buybacks rose to $5,084m in FY2025 while R&D fell to $15,789m — still R&D > buybacks by 3.1× [S6]. The claim that buybacks were crowding out research at these firms in FY2024 is therefore **not supported by the filings** (see finding A1-PHARMA-009, DISPROVEN).
2. **Pfizer is the outlier in the other direction:** it spent more on selling, informational and administrative expenses ($14,730m, 23.2% of revenue) than on R&D ($10,822m, 17.0%) [S3].
3. **BMS's cash-heavy year was acquisition, not repurchase.** Total acquired IPR&D of $13,400m (27.7% of revenue) exceeded its $11,159m R&D expense; the 10-K attributes it to *"a one-time, non-deductible Acquired IPRD charge resulting from the Karuna asset acquisition and SystImmune collaboration"* [S2]. Counting only "R&D expense" understates what these firms actually spend on obtaining R&D.

This is a structural fact, not evidence of misconduct in either direction. It also means "R&D as % of revenue" is a poor integrity metric on its own: it says nothing about whether the R&D was designed, reported or published well (lanes B/C).

## 3. Patents, exclusivity and what happens at loss of exclusivity

**Keytruda (Merck).** The FY2024 10-K's patent table lists *"Keytruda 2028 (8) 2031 2032-2033 2028"* for US / EU / Japan / China, and the risk section states: *"the Company expects U.S. sales of Keytruda to decline beginning in January 2028 upon implementation of government pricing under the IRA, and to further decline upon loss of market exclusivity following expiration of the U.S. compound patent in December 2028… loss of market exclusivity in Europe for Keytruda in 2031 following compound patent expiration"* [S1]. So there are two distinct cliffs: a Medicare negotiated price from **1 Jan 2028**, then US compound-patent expiry in **December 2028**.

**There is no Orange Book patent count for Keytruda, because Keytruda is a biologic.** Fetching the FDA Orange Book's full patent/product data files (dated 2026-12-11) [S9] and searching the 49,166 product rows returns **zero** entries for pembrolizumab, nivolumab, atezolizumab or durvalumab. Keytruda, Opdivo, Darzalex, Tecentriq and Enhertu are licensed under BLAs; they sit in the Purple Book system with 12-year data exclusivity and the BPCIA "patent dance", not in the Hatch-Waxman patent listing. The direct consequence: there is **no public, FDA-maintained count** of Keytruda's patents the way there is for small molecules, and the "how many patents" question can only be answered from litigation or from the 10-K's single expiry year. That is a real transparency asymmetry, and it is the finding.

**Small-molecule contrast — Imbruvica (AbbVie/Pharmacyclics, NDA 205552, first approved 2013).** The same Orange Book data shows **97 listed patents** for the 70 mg capsule, **104–106** for the tablet products, with listed expiries extending to **October 2033 and September 2036** [S9] — i.e. 23 years after approval on a product whose core compound patent had already run. This is the documented "patent thicket" pattern; it is a commercial decision about how to use the patent system, not by itself misconduct.

**What loss of exclusivity actually does — Revlimid (BMS/Celgene).** BMS's 10-K documents the mechanism and the outcome: *"as a result of patent settlements, generic entry for Revlimid in the UK began on January 18, 2022, and in various other European countries on February 18, 2022. Similarly, in the U.S., following patent settlements, certain companies have begun marketing generic lenalidomide pursuant to volume-limited licenses. The licenses will no longer be volume-limited beginning on January 31, 2026"* [S2]. The financial effect is in the same filing: Revlimid revenue fell from **$9,978m (FY2022) to $5,773m (FY2024), −42%**, with *"U.S. revenues decreased 4% in 2024 primarily due to generic erosion"* [S2]. The Orange Book shows only **2** listed Revlimid patents, latest expiry March 2028 [S9] — the generics arrived early through settlement, not patent expiry. LOE is therefore negotiated, not automatic, and the negotiation is between litigants.

## 4. Federal pricing: Medicare Part B and launch prices

CMS publishes the authoritative per-drug series, *Medicare Part B Spending by Drug* (dataset 76a714ad-3a2c-43ac-b76d-9dadf8f7d890), including a computed average sales price per billing unit and spending per beneficiary year [S10]. FY2024 values from the CMS file (HCPCS level):

| Drug | Part B spending 2024 | Beneficiaries | Spending/beneficiary | Avg sales price (per unit) |
|---|---|---|---|---|
| Keytruda (J9271, 1 mg) | **$5,988,521,233** | 75,361 | $79,464 | $56.98/mg |
| Darzalex Faspro (J9144, 10 mg) | $2,530,411,475 | 26,517 | $95,426 | $50.06/10 mg |
| Opdivo (J9299, 1 mg) | $1,933,800,338 | 26,951 | $71,752 | $31.38/mg |
| Tecentriq (J9022, 10 mg) | $677,665,952 | 10,191 | $66,496 | $85.24/10 mg |
| Enhertu (J9358, 1 mg) | $581,465,185 | 8,410 | $69,139 | $27.54/mg |
| Darzalex (J9145, 10 mg) | $149,876,829 | 2,246 | $66,730 | $63.08/10 mg |

Keytruda was therefore **$5.99 billion of Medicare Part B spending in 2024** — and CMS's implicit price ($56.98 per mg) lets the annual cost of therapy be computed: at the label dose of 200 mg every 3 weeks (~3,466 mg/year) that is roughly **$197,000 per patient-year at ASP** (derived by this lane from CMS's published ASP; not a CMS figure). That is the arithmetic link between the per-mg price CMS publishes and the per-patient cost that drives the Part B total.

**Launch prices: UNRESOLVED.** I could not retrieve a primary-record number for the median annual launch price of new oncology drugs. Two recent, on-point peer-reviewed sources were identified and read only as abstracts (both journals block full text): Dusetzina et al., *JAMA* 2025;334(6):536-538, on launch prices and price increases for self-administered anticancer drugs in Medicare Part D, 2010–2024 [S11], and Shanmugam et al., *JAMA* 2026;336(16):1465-1467, on launch price trends before and after the Inflation Reduction Act [S12]. Neither abstract carries the figure, and I did not invent one. **Next step: obtain either paper's full text before any median launch price is quoted in the final report.**

## 5. Acquisitions of cancer companies

All three from the acquirer's own FY2024 10-K (primary):

- **Pfizer–Seagen.** *"On December 14, 2023 (the acquisition date), we acquired Seagen… for $229 per share in cash. The total fair value of the consideration transferred was $44.2 billion ($43.4 billion, net of cash acquired)"* [S3]. Pfizer also discloses how the price was allocated: *"$7.5 billion of developed technology rights… and $19.9 billion of in-process research and development (IPR&D)"* [S3]. Nearly half the purchase price was booked as pipeline, not marketed drugs — a concrete measure of what the market paid for unapproved research. Pfizer financed it partly with *"$31 billion of long-term debt issued in May 2023"* [S3].
- **BMS–Karuna.** *"BMS acquired all of the issued and outstanding shares of Karuna's common stock for $330.00 per share in an all-cash transaction for total consideration of $14.0 billion, or $12.9 billion net of cash acquired… funded primarily with debt proceeds"*, accounted for as an asset acquisition, generating a **$12.1 billion** acquired-IPRD charge [S2]. Note the asset is Cobenfy (schizophrenia), not oncology — evidence that the same balance sheet funds both, and that BMS's largest 2024 deal was outside cancer.
- **Merck–Acceleron:** the FY2024 10-K contains **no** mention of Acceleron (0 matches), so I could not verify it from a primary record in this lane. UNRESOLVED (it closed in 2021 and predates the FY2024 filing's comparative disclosures; the FY2021 10-K would be the record).

## 6. Documented cases in which commercial incentives visibly shaped a decision

I could verify **one** case from a primary record inside this lane's budget, and it is a pricing/legal decision rather than a research decision:

- **Merck and the IRA (commercial/legal decision, CONFIRMED).** Merck's FY2024 10-K states: *"the Company expects that in 2026 HHS will include Keytruda in a subsequent selection of products to undergo IRA price setting, with such price to become effective on January 1, 2028 and the Company expects that, as a result, U.S. sales of Keytruda will decline after that time"* and *"The Company has sued the U.S. government regarding the IRA's Program"* [S1]. A company projecting a $29.5bn product's revenue decline from a legislated price and litigating against it is a documented commercial response to policy — labelled **commercial-decision**, not misconduct.

Two further candidate cases (accelerated-approval indication withdrawals after failed confirmatory trials; the 2011 Avastin breast-cancer indication withdrawal) were **not** verified against FDA primary documents within budget and are deliberately **not** asserted here; they are logged in notes.md as the next checks. Nothing in this lane's records supports a misconduct finding, and none is alleged.

## Bottom line for the parent report

- Oncology concentration is extreme and company-disclosed: Keytruda 46–49% of Merck's revenue; J&J oncology $20.8bn; BMS growth portfolio carried by Opdivo ($9.3bn → $10.0bn).
- The "buybacks instead of R&D" narrative is **not** what FY2024 filings show (R&D 17–28% of revenue; buybacks 0–2%). The real capital-allocation story is acquisition: $44.2bn for Seagen (with $19.9bn booked as IPR&D) and $14.0bn for Karuna.
- Exclusivity is the mechanism that converts research into profit, and its end is dated and disclosed: Keytruda US compound patent December 2028, EU 2031; Revlimid already −42% from 2022 as settlement-licensed generics scaled.
- The transparency gap is structural: biologics have no Orange Book patent listing, so patent-thicket scrutiny that works for Imbruvica (97–106 listed patents) simply cannot be applied to Keytruda by the same route.
