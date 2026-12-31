# Cancer Research Transparency and Pharmaceutical Accountability

**Independent investigation. Report date: 2026-12-31.**
Repository: <https://github.com/jlaiii/cancer-research-transparency>
Case folder: `/root/research/cancer-research-transparency/`

**How to read this.** Every significant claim carries a **finding id** (e.g. `B1-LTR-001`, full
record in `data/findings.csv` and `data/findings.json`) and a **primary source URL**. Sources are
indexed in `SOURCES.md`. The six topic write-ups in `research/` carry the detail; this report is
the synthesis. Twenty-four of the highest-stakes claims were re-checked from scratch by
independent verifiers who had not gathered them (`team-work/G*-verify/`); the verdicts are in
`data/findings.csv` under `verified_by`.

Findings: **104** — 62 CONFIRMED, 34 SUPPORTED, 3 UNRESOLVED, 5 DISPROVEN. 185 unique sources
fetched. Independent verification: **20 of 24 tested claims VERIFIED, 4 PARTIALLY-VERIFIED, 0
CONTRADICTED**.

---

## 1. Executive summary

**No claim that a cancer cure has been suppressed survived contact with the record. No case in
this investigation meets the standard for deliberate suppression — a primary document showing
intentional withholding of a useful result.** What the record does show is a set of measurable
structural facts about how cancer research is funded, run, reported and priced, and three
documented failure modes: results that are never posted, endpoints that are not what the
registration said, and a literature in which image duplication and paper-mill output are real but
far from universal.

The six conclusions the evidence supports:

1. **Most completed cancer trials never post results, and enforcement is close to absent.** Of
   13,086 completed interventional studies returned by a ClinicalTrials.gov "cancer" condition
   search with a primary completion date in 2016–2021, **8,620 (65.9%) had no results posted**
   (`B1-LTR-001`, re-verified). The FDA has issued **11 notices of noncompliance in the history of
   the FDAAA 801 regime** (`B1-LTR-005`). Under-posting is not an industry phenomenon: industry
   posted 50.0% of its completed trials, the university/hospital class 26.5% (`B1-LTR-004`).
2. **Sponsorship bias is measurable and modest, not a conspiracy.** The Cochrane review of 75
   papers finds industry-sponsored studies more often report sponsor-favourable results (RR 1.27)
   and conclusions (RR 1.34) (`A2-LTR-001`). 15,585 US medical oncologists received $509m in
   industry payments over 2014–2019 (`A2-LTR-002`). But the hypothesis that endpoint switching is
   worse in industry trials is **DISPROVEN** in the one study that measured it (adjusted OR 0.22)
   (`B2-LTR-004`), and conflicts on FDA advisory committees fell to zero with no association with
   votes (`A2-LTR-007`).
3. **The money loop is exclusivity, not research intensity.** Keytruda was 45.9% of Merck's
   FY2024 revenue and 48.7% of FY2025 (`A1-PHARMA-001`); Merck spent 28.0% of revenue on R&D and
   13.7× more on R&D than on buybacks (`A1-PHARMA-002`); the popular "buybacks instead of
   research" claim fails for BMS and Pfizer, which repurchased no shares in FY2024
   (`A1-PHARMA-004`, DISPROVEN). What the cash goes to is acquisition — $44.2bn for Seagen, $19.9bn
   of it booked as in-process R&D (`A1-PHARMA-009`).
4. **Cancer drugs produce very large gains in some diseases, gains on the wrong endpoint in
   others, and a small average effect.** Five-year overall survival in advanced melanoma went from
   26% to 52% on nivolumab plus ipilimumab (`C1-LTR-001`); in resected EGFR-mutated lung cancer,
   adjuvant osimertinib moved 5-year survival from 78% to 88% (`C1-LTR-003`). Against that, three
   bevacizumab trials produced progression-free survival gains with no overall survival gain and,
   in two, worse quality of life (`C1-LTR-006/007/008`); across 68 EMA indications only 35% had a
   survival gain at approval, median 2.7 months (`C1-LTR-011`).
5. **Misconduct is documented in specific cases and the literature-level rate is low.** 782 of
   20,621 Western-blot papers (3.8%) contained at least one figure with inappropriate image
   duplication (`D1-FRAUD-001`). Dana-Farber requested 6 retractions and 31 corrections in January
   2024 (`D1-FRAUD-002`); the notices describe assembly errors, not fabrication (`D1-FRAUD-003`).
   In a survey of retracted cancer papers, fraud was the stated reason in 28.4% and error in 24.2%
   (`D1-FRAUD-010`). **Retraction is not proof of fraud, and image duplication has innocent
   causes.**
6. **Public money seeds the field and the public does not get the price benefit.** NCI's FY2026
   appropriation is $7.352bn, 15.0% of the NIH total (`F1-PUB-001`), against industry oncology R&D
   estimated above $80bn a year (`F1-PUB-002`). The NCI surgery branch's CD19 CAR work was
   exclusively licensed to Kite (`F1-PUB-005`) and the licensed product listed at $475,000
   (`F1-PUB-008`, SUPPORTED). March-in was refused for Xtandi in 2023 and again on appeal in 2024
   (`F1-PUB-006`).

**The most defensible one-sentence answer to the brief's central question:** patients, researchers
and the public are not being told an accurate picture — not because a cure is hidden, but because
about two-thirds of completed cancer trials have no results on the registry they were registered
on, a majority of drug approvals rest on surrogate endpoints, and the price of a cancer drug is
set by the length of its patent, not by the size of its benefit.

---

## 2. Most important verified discoveries

| # | Discovery | Finding | Status | Verified by |
|---|-----------|---------|--------|-------------|
| 1 | 8,620 of 13,086 completed cancer trials (65.9%) have no results posted on ClinicalTrials.gov | `B1-LTR-001` | CONFIRMED | G1 V1 VERIFIED |
| 2 | 11 FDA notices of noncompliance under FDAAA 801 in the programme's whole history | `B1-LTR-005` | SUPPORTED | G1 V3 VERIFIED |
| 3 | Median 538 days from primary completion to results (day-precision subset); 11% within one year | `B1-LTR-003` | CONFIRMED | G1 V2 PARTIALLY-VERIFIED (corrected) |
| 4 | Industry posts more often than academia (50.0% vs 26.5%); NIH best at 75.7% | `B1-LTR-004` | SUPPORTED | lane B1 (not in G sample) |
| 5 | 19.2% of 755 phase 3 oncology RCTs had a primary endpoint change; 70.3% undisclosed | `B2-LTR-003` | SUPPORTED | G1 V4 VERIFIED |
| 6 | FDA withdrew bevacizumab's breast-cancer indication effective 18 Nov 2011 after PFS-only gains | `B2-LTR-008` | CONFIRMED | G1 V5 VERIFIED |
| 7 | Industry sponsorship → favourable results RR 1.27, favourable conclusions RR 1.34 | `A2-LTR-001` | CONFIRMED | G4 V15 VERIFIED |
| 8 | Keytruda 45.9% of Merck FY2024 revenue, 48.7% of FY2025 | `A1-PHARMA-001` | CONFIRMED | G2 V6 VERIFIED |
| 9 | Keytruda US compound patent expires Dec 2028; as a biologic it has no Orange Book listing | `A1-PHARMA-005` | CONFIRMED | G2 V7 VERIFIED |
| 10 | Medicare Part B spent $5.99bn on Keytruda in 2024 for 75,361 beneficiaries | `A1-PHARMA-008` | CONFIRMED | G2 V8 VERIFIED |
| 11 | NCI FY2025 $7.224bn / FY2026 $7.352bn = 14.9% / 15.0% of NIH | `F1-PUB-001` | CONFIRMED | G2 V9 VERIFIED |
| 12 | Drug development cost estimates span $113m to over $6bn depending on method | `C2-003` | CONFIRMED | G3 V10 corrected |
| 13 | Median US monthly launch price of new cancer drugs $5,790 → $14,580, no association with benefit | `C2-004` | CONFIRMED | G3 V14 VERIFIED |
| 14 | 3.8% of 20,621 Western-blot papers had inappropriate image duplication | `D1-FRAUD-001` | CONFIRMED | G4 V18 VERIFIED |
| 15 | Dana-Farber requested 6 retractions and 31 corrections, 22 Jan 2024 | `D1-FRAUD-002` | CONFIRMED | G4 V16 VERIFIED |
| 16 | ORI found Potti guilty of research misconduct, 9 Nov 2015, nine papers | `D1-FRAUD-004` | CONFIRMED | G4 V17 VERIFIED |
| 17 | CAPP2: aspirin in Lynch syndrome, CRC HR 0.65, publicly/charitably funded, no industry sponsor | `E1-LTR-001` | CONFIRMED | G5 V20 VERIFIED |
| 18 | 4.90% of advanced-cancer patients would benefit from genome-targeted therapy; 12.46% from checkpoint inhibitors | `C1-LTR-009/010` | SUPPORTED | G5 V22 PARTIALLY-VERIFIED (attribution corrected) |
| 19 | Xtandi march-in refused 21 Mar 2023 (NIH) and 5 Feb 2024 (HHS) | `F1-PUB-006` | CONFIRMED | G3 V12 VERIFIED |
| 20 | Phase I → approval probability in oncology: 5.1% (industry data) and 3.4% (independent analysis) | `C3-LTR-001/002` | CONFIRMED | lane C3 |

---

## 3. Pharmaceutical financial incentive findings

**Revenue is concentrated on a handful of products.** Merck's audited 10-K reports Keytruda sales
of $29,482m of $64,168m total sales in FY2024 (45.9%) and $31,641m of $65,011m in FY2025 (48.7%)
(`A1-PHARMA-001`, <https://www.sec.gov/Archives/edgar/data/310158/000162828025007732/mrk-20241231.htm>).
BMS's Opdivo was $9,304m in FY2024 rising to $10,049m in FY2025; Pfizer's Ibrance $4,367m; J&J's
oncology segment $20,781m (Darzalex $11,670m); AbbVie's Imbruvica $3,347m; AstraZeneca's Tagrisso
$6,580m (`A1-PHARMA-001/012`).

**Research spending is real; buybacks are not the story this year.** R&D was 28.0% of Merck's
revenue ($17,938m) against $1,306m of repurchases — 13.7× (`A1-PHARMA-002`); BMS spent 23.1% on
R&D ($11,159m) versus 17.4% on SG&A and repurchased **zero** shares (`A1-PHARMA-003`); Pfizer
spent $10,822m on R&D, $14,730m on selling and administration, and repurchased no shares
(`A1-PHARMA-003`). The claim that these three companies were buying back stock instead of funding
research is **DISPROVEN** for FY2024 and scoped to those firms (`A1-PHARMA-004`). Capital went into
acquisitions: Pfizer–Seagen $44.2bn ($19.9bn in-process R&D); BMS–Karuna $14.0bn ($12.1bn
acquired-IPR&D charge) (`A1-PHARMA-009`).

**The clock is exclusivity.** Merck dates Keytruda's US compound patent to December 2028 (EU
exclusivity 2031; two further patents in the same family run to May/November 2029) and expects its selection for Medicare price negotiation in 2026 with a price
from 1 January 2028 (`A1-PHARMA-005/010`). Because it is a BLA-licensed biologic (BLA125514) it
does not appear in the FDA Orange Book at all — the Orange Book has zero rows for pembrolizumab,
nivolumab, atezolizumab or durvalumab. The patent-thicket problem is measurable only for small
molecules: Imbruvica has 97–106 listed patents expiring 2033–2036, Revlimid two patents to 2028
(`A1-PHARMA-006`). Revlimid's loss of exclusivity was negotiated: generic lenalidomide entered
under settlement licences with volume caps ending 31 January 2026 (`A1-PHARMA-007`).

**Pricing evidence.** Medicare Part B: Keytruda $5.989bn for 75,361 beneficiaries (ASP $56.98 per
mg), Darzalex Faspro $2.530bn, Opdivo $1.934bn in 2024 (`A1-PHARMA-008`). The median monthly US
launch price of new cancer drugs rose from $5,790 (2009–10) to $14,580 (2018–19) with **no
association between price and clinical benefit** across 47 solid-tumour drugs (`C2-004`); ICER's
2025 report put the 2024 median annual list price of the 16 new oncology drugs at $442,645 (net
$403,823). Development cost is the contested figure used to justify prices: DiMasi's mean
capitalised $2,558m (2013$) versus Wouters's median $1,141.7m (2018$, corrected 2022) from public
records for 63 of 355 approvals, with peer-reviewed estimates spanning $113m to over $6bn
(`C2-001/002/003`, corrected after verification).

**Conflicts of interest.** 15,585 US medical oncologists received 2,209,337 payments totalling
$509.2m in 2014–2019; the total value of consulting payments grew an estimated 13.7% a year (consulting was 2.8% of payment volume, 31.1% of value); in 2018, 139 oncologists
(1% of 10,620) received 37% of all payments (`A2-LTR-002`, corrected totals after verification).
46.4% of NCCN guideline panelists reported at least one financial conflict (`A2-LTR-006`); only
39.5% of 418 publications by the 50 highest-paid physicians fully disclosed relevant ties when
checked against payment records (`A2-LTR-005`); the 2018 Memorial Sloan Kettering case (Baselga,
~$3.5m from nine companies, no disclosure in ~60% of ~180 papers, resignation 13 September 2018,
followed by an external review finding "serious noncompliance" but no intentional misconduct or
patient harm) is the best-documented senior-level case (`A2-LTR-003`).

**What a financial relationship does and does not establish.** In the Cochrane pooling, industry
sponsorship is associated with favourable results and conclusions but there was *no difference on
most standard risk-of-bias domains* (`A2-LTR-001`) — the mechanism is more consistent with design
and framing choice than with data fabrication. Conflicts on FDA's Oncologic Drugs Advisory
Committee fell from 40% (2000) to 0% (2014) and were not associated with votes (`A2-LTR-007`).
See `research/pharmaceutical-economics.md`.

---

## 4. Clinical trial transparency findings

**Original measurement (this investigation).** Query: ClinicalTrials.gov API v2,
`query.cond=cancer`, `filter.overallStatus=COMPLETED`, primary completion 2016-01-01 to
2021-12-31, interventional. Result: 13,086 studies; 4,466 with results; **8,620 without
(65.9%)**. Restricting to trials whose deadline passed at least five years ago: 7,160 of 10,900
(65.7%); excluding phase 1: 61.8% (`B1-LTR-001/002`, re-verified independently).

Caveats that the number carries and that a careful reader must hold: the condition search is a
synonym match, overall status is sponsor-reported, the denominator includes trials never required
to report (phase 1, non-US, non-drug), and "no results" means none on ClinicalTrials.gov — not
none in a journal (`B1-LTR-001` verification). With those caveats stated, the share has one
robust interpretation: **the registry does not function as a record of what was found.**

**Timeliness.** Among 3,651 results-posted trials with day-precision dates, median 538 days from
primary completion to results first posted, 11.0% inside 365 days; across all 4,466, median ~555
days and 11.3% (`B1-LTR-003`, corrected after verification).

**Enforcement.** 11 Notices of Noncompliance in the programme's history, one of them a cancer
trial — NCT03099499 (ONC201, Fox Chase), which posted 2,226 days late (`B1-LTR-005/007`). No
civil monetary penalty is publicly documented, although FDA has authority to seek up to $10,000
per day.

**Who fails.** Industry 50.0% posted; university/hospital class 26.5%; NIH 75.7%; network 68.6%;
18 large US cancer centres 54.1% (MD Anderson 63%, MSK 61%, Duke 28%, Michigan 18%)
(`B1-LTR-004`). Six named industry trials sit 6–10 years past completion with no registry results
(AbbVie, Galena, Celldex, NewLink, Genentech; `B1-LTR-006`), and three of the six have journal
publications while their registry entries stay blank.

**Selective reporting.** Registry-versus-paper primary-outcome discrepancy: 18.5% of 65 phase 3
trials (`B2-LTR-002`), 19.2% of 755 (`B2-LTR-003`, 70.3% undisclosed), 12.2% of 74
(`B2-LTR-005`), 23% of 101 colorectal trials (`B2-LTR-006`); the methodological anchor is Chan
2004 (62% of 102 trials, general medicine; `B2-LTR-001`). The bigger measured problem is
unplanned endpoints: 37.8% of trials reported endpoints never planned, and only 64.4% of planned
non-primary endpoints were reported (`B2-LTR-005`). The hypothesis that industry switching is
worse is **DISPROVEN** (adjusted OR 0.22 for for-profit funding; `B2-LTR-004`).

**Surrogates.** 27% of 161 FDA solid-tumour approvals 2017–2021 rested on unequivocal
overall-survival evidence (`B2-LTR-007`); 24 of 68 EMA indications 2009–2013 had a survival gain at
approval, median 2.7 months, and 49% were still uncertain after 5.4 years (`C1-LTR-011`). Of 129
cancer indications granted accelerated approval 2013–2023, 22% of those with 5+ years of follow-up
were withdrawn and 43% showed an OS or quality-of-life benefit (`B2-LTR-009`).

**The cleanest case.** Bevacizumab in breast cancer: E2100 showed PFS 11.8 vs 5.9 months (HR 0.60)
with no OS gain (26.7 vs 25.2 months, HR 0.88, P=0.16) and no quality-of-life improvement
(`C1-LTR-006`); the confirmatory AVADO and RIBBON1 trials failed to verify benefit; FDA's final
decision, effective 18 November 2011, withdrew the indication (77 FR 11554, published 27 February
2012) (`B2-LTR-008`). Classification: commercial decision plus a surrogate-endpoint failure, not
misconduct. See `research/clinical-trial-transparency.md`.

---

## 5. Cancer treatment effectiveness findings

**Where the evidence is strong.** Five-year overall survival in advanced melanoma: 52%
(nivolumab + ipilimumab) vs 44% (nivolumab) vs 26% (ipilimumab) in CheckMate 067, n=945
(`C1-LTR-001`). First-line PD-L1-high NSCLC: 31.9% vs 16.3% at five years with pembrolizumab, 66%
crossover (`C1-LTR-002`). Resected EGFR-mutated NSCLC: adjuvant osimertinib, 24-month DFS 52%→89%
overall (HR 0.20; primary endpoint stage II–IIIA 44%→90%, HR 0.17) and 5-year OS 78%→88%
(HR 0.49) (`C1-LTR-003`). Refractory large B-cell lymphoma: CD19 CAR-T 83% ORR, 58% CR in a
single-arm trial (`C1-LTR-004`). BRAF-mutant melanoma: vemurafenib 48% vs 5% response, OS HR 0.37
(`C3-LTR-006`). Adjuvant trastuzumab in HER2+ early breast cancer: DFS HR 0.76, OS HR 0.74 at 10
years (HERA) (`C1-LTR-005`). Where chemotherapy is curative (testicular germ-cell tumours,
Hodgkin lymphoma, childhood ALL), cure rates remain the highest in oncology (`C1-LTR-012`).

**Where the benefit is on the wrong endpoint.** E2100 (`C1-LTR-006`); RTOG 0825 in newly
diagnosed glioblastoma — PFS 10.7 vs 7.3 months (HR 0.79) but OS 15.7 vs 16.1 (HR 1.13) and worse
patient-reported quality of life and neurocognition (`C1-LTR-007`); AVAglio — PFS HR 0.64, OS HR
0.88 (`E1-LTR-003`); BELOB — PFS 1.5→4.2 months (HR 0.49), no OS gain (`C1-LTR-008`). In each
case the drug received or kept a regulatory pathway on a surrogate that did not translate.

**How big the average benefit is.** Of 68 EMA-approved indications 2009–2013, 35% had an OS gain
at approval, median 2.7 months, and after 5.4 years 49% still lacked conclusive evidence of OS or
quality-of-life benefit (`C1-LTR-011`; same cohort as `C2-006`).

**How many patients benefit.** Two 2018 label-based analyses: 4.90% of all US patients with
advanced cancer would benefit from genome-targeted therapy (8.33% eligible; Marquart, Chen &
Prasad) and 12.46% would respond to checkpoint inhibitors (43.63% eligible; Haslam & Prasad, JAMA
Network Open 2019). These are model estimates from label response rates, not observed outcomes,
and apply to the 2018 approval landscape (`C1-LTR-009/010`, `C3-LTR-005`, attribution corrected
after verification).

**Attrition and translation.** Oncology has the lowest phase I → approval probability: 5.1%
(industry data 2006–2015) and 3.4% (independent 406,038-trial analysis) (`C3-LTR-001/002`). Amgen
reproduced 6 of 53 landmark preclinical papers (`C3-LTR-003`); a pre-registered replication
programme found replication effects a median 85% smaller (`C3-LTR-004`). There is **no reliable
published estimate** of how often animal results predict human efficacy (`C3-LTR-012`,
UNRESOLVED).

**Emerging modalities, as of 2025 evidence.** The lead mRNA cancer vaccine (mRNA-4157/V940 +
pembrolizumab) has one randomised phase 2b result: RFS HR 0.561, **p=0.053**, n=157; phase 3 to
2029 (`C3-LTR-007`). Tarlatamab (DLL3 bispecific) was approved on a 99-patient phase 2 with 40%
response rate (`C3-LTR-008`). No CAR-T has a randomised phase 3 result in a solid tumour
(`C3-LTR-009`). Circulating-tumour-DNA guidance in stage II colon cancer halved chemotherapy use
(15% vs 28%) with non-inferior recurrence-free survival — a chemotherapy-sparing result, not a
survival gain (`C3-LTR-010`). Magrolimab, promoted on mouse and phase 1b data, failed both phase
3 trials (`C3-LTR-011`). See `research/treatment-effectiveness.md`.

---

## 6. Documented scientific misconduct cases

| Case | What the record establishes | Finding | Status |
|------|-----------------------------|---------|--------|
| Image duplication prevalence | 782 of 20,621 Western-blot papers (3.8%) had ≥1 figure with inappropriate duplication; journal rates 0.3%–12.4% (PLoS One 4.3% excluded); no single cancer-biology rate reported | `D1-FRAUD-001` | CONFIRMED |
| Dana-Farber, Jan 2024 | 22 Jan 2024: 6 retraction requests + 31 corrections across Glimcher, Hahn, Ghobrial, Anderson; 16 papers under review; 3 cleared. Notices describe figure-assembly errors, one author disagreed. Notice existence re-confirmed (Science DOI; Leukemia PMID 39438590); a lane's count of 'at least nine' notices could not be reproduced in two re-checks | `D1-FRAUD-002/003` | CONFIRMED |
| Anil Potti / Duke | ORI finding of research misconduct 9 Nov 2015 (80 FR 69230), nine papers, settlement neither admits nor denies. The $112.5m Duke FCA settlement (25 Mar 2019) is a separate matter (Airway Physiology Lab technician, 30 grants) and does not name Potti | `D1-FRAUD-004/005` | CONFIRMED |
| Tumor Biology mass retraction | April 2017: 107 articles retracted because the publisher had "strong reason to believe that the peer review process was compromised"; a 16 June 2017 update notes some authors were not at fault; cause was fake peer review | `D1-FRAUD-006` | CONFIRMED |
| Paper mills | ML screen flagged 261,245 of 2,647,471 cancer papers (9.87%) as textually resembling retracted papers — authors warn of ~30% false positives; a 2026 preprint puts cancer retractions at 0.28% of 2.72m Scopus papers | `D1-FRAUD-007/009` | SUPPORTED |
| Retraction ≠ fraud | In 571 retracted cancer papers, fraud was the stated reason in 28.4%, error in 24.2% | `D1-FRAUD-010` | SUPPORTED |
| Burzynski, FDA | 3 Dec 2013 Warning Letter: failed monitoring, failed to correct misclassified tumour responses in 9 of 27 subjects, consent failures | `E1-LTR-006` | CONFIRMED |

**What is not established.** No finding here documents fabrication by a named senior scientist in
a way a court or regulator has confirmed, beyond the ORI finding against Potti. The Dana-Farber
notices do not allege intent. Image duplication has innocent causes (reuse of a control panel,
mis-assembly) and the prevalence study's authors say so. **A retraction is a statement that the
record is unreliable, not a statement about why.** See `research/scientific-integrity.md`.

---

## 7. Evidence of unpublished or suppressed research

**Suppression: no finding.** No primary record of deliberate withholding of a useful result was
located. One specific sub-claim — that a sponsor refused to publish a completed trial — could not
be documented; where the long-overdue trials had publications, the registry entry was empty, not
the literature (`B1-LTR-008`, UNRESOLVED). The pattern is a reporting failure, not concealment.

**Overlooked for structural reasons.** Aspirin in Lynch syndrome (CAPP2): 861 randomised, aspirin
600 mg/day for ~2 years, mean 10-year follow-up, colorectal cancer 40/427 vs 58/434, ITT HR 0.65
(0.43–0.97), p=0.035, per-protocol HR 0.56; funded by Cancer Research UK, EU, MRC, NIHR, Bayer
Pharma and the Barbour Foundation (`E1-LTR-001`). Only 7 aspirin/Lynch trials are registered, all
academic — a public-good funding gap, not suppression (`C2-007`). Metformin in breast cancer
(MA.32, 3,649 patients) was null (HR 1.01) (`C2-008`); DCA has 9 registered studies, all phase
I/II, largest n=50 (`E1-LTR-009`).

**Promise that failed in phase 3 (failed treatments, not suppressed ones).** Selumetinib in
uveal melanoma: phase II PFS HR 0.46 → SUMIT PFS HR 0.78, p=0.32 (`E1-LTR-002`). Bevacizumab in
glioblastoma: AVAglio PFS HR 0.64, OS HR 0.88 (`E1-LTR-003`). Nivolumab in recurrent
glioblastoma: OS 9.8 vs 10.0 months, HR 1.04 (`E1-LTR-004`).

**The "suppressed cure" narratives fail against their own records.** Burzynski's antineoplastons:
no randomised evidence ever published; NCI's own 1991–95 phase II enrolled 9 patients, none of 6
assessable regressed; the only registered phase 3 (NCT01260103) was withdrawn by the sponsor; the
company's SEC 10-K acknowledges no approval anywhere; FDA Warning Letter (2013) and a Texas
appeals court reinstating a licence suspension with 10 years' probation (`E1-LTR-005/006/007`,
DISPROVEN as a suppressed cure). Laetrile: 178-patient randomised trial, no benefit, cyanide
toxicity, and a unanimous Supreme Court decision against a right of access (`E1-LTR-008`).

**Funding as a cause of abandonment.** The 2013 sequestration cut NIH by ~5% ($1.55bn) and funded
~700 fewer grants; NCI project counts fell from 69,848 to 67,701 (`E1-LTR-010`). At least one
registered cancer trial was terminated explicitly for lack of funding with its phase II portion
never conducted (NCT00369629) (`E1-LTR-011`).

See `research/unpublished-research.md`.

---

## 8. Public funding and commercialisation findings

- **NCI appropriations:** $7.224bn (FY2025, continuing resolution at FY2024 level, P.L. 119-4)
  and $7.352bn (FY2026, P.L. 119-75); 14.9% and 15.0% of NIH totals of $48.500bn and $48.993bn;
  15.4% and 15.5% excluding ARPA-H (`F1-PUB-001`, re-verified).
- **Scale comparison:** industry oncology R&D >$80bn a year (2024 estimate) → roughly 11:1
  against the NCI budget; PhRMA members' total R&D $104.3bn → 14.4:1 (`F1-PUB-002`, SUPPORTED;
  an audited oncology-only industry figure does not exist).
- **The 210-drug claim:** Galkina Cleary et al. (PNAS 2018) found NIH-linked publications
  associated with every one of the 210 NMEs approved 2010–2016, >$100bn in linked project costs
  (~20% of the NIH budget); the authors say the funding was "focused primarily on the drug targets
  rather than on the NMEs themselves" (`F1-PUB-003`). The critique is about attribution: any
  linked publication pulls a whole grant in (`F1-PUB-004`).
- **Transfer to private hands:** NIH gave Kite an exclusive licence in 2015 to a government-owned
  CD19 CAR patent family from the NCI surgery branch (FR 2015-15657, patent application
  62/006,313) (`F1-PUB-005`); tisagenlecleucel listed at $475,000 (`F1-PUB-008`, SUPPORTED —
  price from a Health Affairs commentary).
- **Bayh-Dole leverage is narrow:** of 313 FDA-approved drugs with a listed patent, NIH-derived
  patents protected exclusivity for 34, representing 0.59% of the $164bn NIH project cost behind
  them (`F1-PUB-007`, SUPPORTED).
- **March-in refused:** Xtandi, a taxpayer-funded prostate cancer drug; NIH denial 21 March 2023
  (Tabak) and HHS denial on appeal 5 February 2024 (Becerra), both citing that the drug is
  "widely available to the public on the market" (`F1-PUB-006`, re-verified).
- **Patent eligibility as an access lever:** the Supreme Court held isolated DNA unpatentable in
  2013 (Myriad), invalidating the isolated BRCA claims while upholding cDNA (`E1-LTR-012`).

See `research/public-funding.md`.

---

## 9. Unresolved allegations

| Allegation | What is missing | Status |
|-----------|-----------------|--------|
| A sponsor refused to publish a completed cancer trial | No primary record of refusal found; where long-overdue trials had papers, the registry was the gap | UNRESOLVED (`B1-LTR-008`) |
| Some cancer results are suppressed | No primary record of intentional withholding | No finding; nothing labelled `deliberate-suppression` |
| Animal-to-human concordance for cancer drugs | Only systematic review reported 0–100% concordance and called the evidence unreliable | UNRESOLVED (`C3-LTR-012`) |
| Median annual launch price of new oncology drugs, from a single primary series | Two JAMA papers identified but publisher full text blocked; ICER's 2024 median ($442,645) used instead | UNRESOLVED (`A1-PHARMA-011`) |
| Whether any FDA civil penalty for non-reporting has ever been imposed | Absence of evidence on the public record only | Not verified (negative) |
| Whether NCI's Kite licence was executed as well as prospective | Federal Register notice is prospective; no executed licence found | SUPPORTED only (`F1-PUB-005`) |
| Authors' disagreement in a Dana-Farber retraction | One Science notice records Claudio Hetz disagreeing with retraction; scope of disagreement not quantified | Reported, single notice |
| Whether NCCN guideline recommendations changed because of a conflict | No study found measuring that | Not tested |

---

## 10. False or misleading claims encountered

**Claims tested and found unsupported (published here as findings in their own right):**

1. **"Pharma buys back stock instead of funding research."** DISPROVEN for FY2024: BMS and Pfizer
   repurchased no shares; Merck bought $1.31bn against $17.94bn of R&D (`A1-PHARMA-004`).
2. **"Outcome switching is worse in industry-sponsored trials."** DISPROVEN in the one measured
   cohort: adjusted OR 0.22 for for-profit funding (`B2-LTR-004`).
3. **"FDA advisory committee conflicts drive votes."** Conflicts fell 40% → 0% and were not
   associated with votes (`A2-LTR-007`).
4. **"A hidden cure exists / a treatment was suppressed."** Burzynski's antineoplastons
   (`E1-LTR-005`), Laetrile (`E1-LTR-008`), dichloroacetate (`E1-LTR-009`): no randomised
   evidence, no regulator finding, no court ruling in their favour; in Burzynski's case the
   sponsor withdrew its own phase 3 and the FDA found misclassified responses.
5. **"The $2.6bn cost of a drug proves prices are fair."** The figure is a mean for 106 drugs from
   10 self-selected firms using unpublished firm data; public-record estimates give a median of
   $1.14bn and peer-reviewed estimates span $113m to over $6bn (`C2-001/002/003`).
6. **"Phase I success in oncology is 5%."** True only from industry data; an independent
   406,038-trial analysis puts it at 3.4% (`C3-LTR-001/002`).

**Claims that are technically true but misleading as usually stated (corrected in this report):**

- "The 538-day median" and "11% met the deadline" hold on the day-precision subset only; the
  all-trials median is ~555 days / 11.3% (`B1-LTR-003`).
- "4.90% benefit from genome-targeted therapy" is Marquart, Chen & Prasad (2018), not Haslam &
  Prasad, and is a model estimate from label response rates, not observed benefit
  (`C1-LTR-009`).
- "210 of 210 drugs came from NIH" means NIH-linked publications exist for the target, not that
  NIH discovered the drug (`F1-PUB-003`).
- "Retractions show fraud" — fraud was the stated reason in 28.4% of retracted cancer papers;
  error in 24.2% (`D1-FRAUD-010`).

---

## 11. Research limitations

1. **Registry counts cannot separate FDAAA-applicable from exempt trials.** "65.9% without
   results" includes phase 1, non-US and non-drug trials never required to post; the applicable
   subset (IND-dependent, not exposed by the API) is smaller and the percentage lower. The claim
   is about what the registry contains, not about legal violation per trial.
2. **"No results" means none on ClinicalTrials.gov**, not absence of publication; the two
   diverge (three of six named overdue trials had papers).
3. **Automated link check:** `scripts/source_validation.py` checked 189 URLs; 55 returned 403 to the
   automated client (publisher and agency bot mitigation), 1 is a POST-only API, and 4 were 404 —
   three of which were checker artefacts and one a moved FDA path; all four are resolved in
   `data/source_url_corrections.md`.
4. **Publisher and agency paywalls/blocking.** Several full texts were abstract-only; the
   ClinicalTrials.gov "History of Changes" endpoint returned HTTP 403 (endpoint-switching examples
   were therefore documented from the literature instead); AACR/Cancer Research notice pages
   blocked; Retraction Watch's CSV mirror 404'd, so no independent paper-mill count.
5. **Financial figures are company-reported.** Revenue, R&D and buyback totals are unaudited by
   this investigation beyond reading the filed 10-K/XBRL; drug-level revenue is not a tagged XBRL
   line.
6. **Cost-of-development figures rest on firm-supplied data** in DiMasi's case; the Wouters
   figure was corrected by JAMA in 2022 and this report uses the corrected values.
7. **Conclusions about intent are outside what the records establish.** A conflict, a price, a
   withdrawal or a retraction are facts; none of them is proof that anyone set out to harm.
8. **Scope:** ~60 publications and 19 curated trials; no systematic review; no patient-level data;
   the paper-mill and retraction-prevalence figures come from third-party studies whose false
   positive rates are acknowledged.
9. **No image forensics were run by this investigation**; prevalence is taken from published
   studies, individual cases from publishers' notices.

---

## 12. Recommended next research areas

1. **Map the FDAAA-applicable subset.** Query the ~13,000-cancer-trial set for drugs and
   US sites to estimate how many of the 8,620 are legally required to report and how many are in
   violation; that converts a registry statistic into an enforcement statistic.
2. **Follow the three named long-overdue trials' publications to registry gaps** at scale: how
   often does a sponsor publish in a journal and leave the registry blank (`B1-LTR-006` exists
   as six; the field needs a rate).
3. **Rebuild the 2018 precision-oncology estimate on 2025 approvals.** The 4.90%/12.46% figures
   are 2018 cross-sectional models; a contemporary estimate is the single most decision-relevant
   missing number.
4. **The "confirmatory trial only after approval" question.** 21% of accelerated approvals had
   confirmatory trials started after approval (Tibau 2025) and 22% of 5-year-follow-up indications
   were withdrawn (`B2-LTR-009`) — track the full cohort against survival outcomes.
5. **Public-funding attribution with a defensible method.** The 210-drug claim and its critique
   are irreconcilable without a pre-registered linkage rule; that is a paper, not a paragraph.
6. **A cost-of-development estimate from company filings.** 10-K pipeline disclosures plus
   discontinued programmes could replace firm-supplied surveys as the evidence base.
7. **Conflict disclosure at the guideline level.** Whether a conflict changes an NCCN or ASCO
   recommendation is untested; the panel-level FCOI data exist for the measurement.

---

*Sources and evidence:* `SOURCES.md` (185 sources), `data/findings.csv` (104 findings),
`data/trials.csv` + `data/trials_enriched.json` (19 trials re-fetched), `data/publications.csv` +
`data/publications_checked.json` (60 DOIs verified, 3 retraction records flagged),
`data/financial-disclosures.csv` (20 rows), `team-work/` (10 lane reports, 5 verification lanes).
*Reproduce:* `python3 scripts/aggregate_findings.py && python3 scripts/build_sources.py &&
python3 scripts/build_research_md.py`; `python3 -m unittest discover -s tests` (13 tests).
