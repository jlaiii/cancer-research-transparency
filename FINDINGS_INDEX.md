# Findings index (curated)

The full machine-readable list is `data/findings.csv` (104 rows) and `FINDINGS.md`. This is the
curated index of the findings that carry the report, grouped by the question they answer.

| ID | Finding | Status | Conf. | Secondary check |
|---|---|---|---|---|
| **Trial transparency** | | | | |
| `B1-LTR-001` | 8,620 of 13,086 completed cancer trials (65.9%) have no results posted | CONFIRMED | HIGH | G1 V1 VERIFIED |
| `B1-LTR-002` | 65.7% missing even for trials ≥5 years past deadline | CONFIRMED | HIGH | — |
| `B1-LTR-003` | Median 538 days to results (day-precision); 11.0% within 1 year | CONFIRMED | HIGH | G1 V2 PARTIAL (corrected) |
| `B1-LTR-004` | Industry 50.0% posted vs university 26.5%; NIH 75.7% | SUPPORTED | MEDIUM | — |
| `B1-LTR-005` | 11 FDA notices of noncompliance, ever; no civil penalty documented | SUPPORTED | MEDIUM | G1 V3 VERIFIED |
| `B1-LTR-007` | NCT03099499: only cancer trial with an FDA enforcement action, 2,226 days late | CONFIRMED | HIGH | own re-fetch |
| `B2-LTR-003` | 19.2% of 755 phase 3 oncology RCTs had a primary endpoint change | SUPPORTED | HIGH | G1 V4 VERIFIED |
| `B2-LTR-004` | Endpoint switching NOT higher in industry trials (OR 0.22) | DISPROVEN | MEDIUM | — |
| `B2-LTR-008` | Bevacizumab breast-cancer indication withdrawn 18 Nov 2011 (PFS-only gains) | CONFIRMED | HIGH | G1 V5 VERIFIED |
| `B2-LTR-009` | 22% of accelerated indications with 5y follow-up withdrawn; 43% showed benefit | SUPPORTED | HIGH | — |
| **Pharmaceutical economics** | | | | |
| `A1-PHARMA-001` | Keytruda = 45.9% of Merck FY2024 revenue, 48.7% of FY2025 | CONFIRMED | HIGH | G2 V6 VERIFIED |
| `A1-PHARMA-002` | Merck R&D $17.94bn (28.0%) = 13.7× buybacks | CONFIRMED | HIGH | — |
| `A1-PHARMA-004` | "Buybacks instead of research" — not supported for FY2024 | DISPROVEN | HIGH | — |
| `A1-PHARMA-005` | Keytruda US compound patent to Dec 2028; no Orange Book listing (biologic) | CONFIRMED | HIGH | G2 V7 VERIFIED |
| `A1-PHARMA-006` | Imbruvica 97–106 listed patents to 2033–2036; Revlimid 2 to 2028 | CONFIRMED | HIGH | — |
| `A1-PHARMA-008` | Medicare Part B 2024: Keytruda $5.99bn / 75,361 beneficiaries | CONFIRMED | HIGH | G2 V8 VERIFIED |
| `A1-PHARMA-009` | Pfizer–Seagen $44.2bn ($19.9bn IPR&D); BMS–Karuna $14.0bn | CONFIRMED | HIGH | — |
| `C2-001`/`C2-002`/`C2-003` | Development cost: $2,558m mean (DiMasi) vs $1,141.7m median (Wouters, corrected); range $113m–$6bn | CONFIRMED | HIGH | G3 V10 PARTIAL (corrected) |
| `C2-004` | Launch price $5,790 → $14,580 monthly, no association with benefit | CONFIRMED | HIGH | G3 V14 VERIFIED |
| `A2-LTR-002` | 15,585 oncologists, $509.2m in industry payments 2014–2019 | CONFIRMED | HIGH | G4 V19 VERIFIED |
| **Scientific integrity** | | | | |
| `A2-LTR-001` | Industry sponsorship → favourable results RR 1.27, conclusions RR 1.34 | CONFIRMED | HIGH | G4 V15 VERIFIED |
| `A2-LTR-003` | Baselga/MSK 2018: ~$3.5m, undisclosed in ~60% of papers, resigned 13 Sep 2018 | CONFIRMED | HIGH | — |
| `A2-LTR-005` | 39.5% full disclosure of 418 publications vs payment records | SUPPORTED | MEDIUM | — |
| `A2-LTR-006` | 46.4% of NCCN panelists report ≥1 financial conflict | CONFIRMED | HIGH | — |
| `A2-LTR-007` | ODAC conflicts 40%→0%, not associated with votes | SUPPORTED | MEDIUM | — |
| `D1-FRAUD-001` | 3.8% of 20,621 Western-blot papers had inappropriate image duplication | CONFIRMED | HIGH | G4 V18 VERIFIED |
| `D1-FRAUD-002` | Dana-Farber 22 Jan 2024: 6 retraction requests, 31 corrections | CONFIRMED | HIGH | G4 V16 VERIFIED |
| `D1-FRAUD-004` | ORI finds Potti guilty of research misconduct, 9 Nov 2015 | CONFIRMED | HIGH | G4 V17 VERIFIED |
| `D1-FRAUD-005` | $112.5m Duke FCA settlement is a different matter, no Potti | CONFIRMED | HIGH | G4 V17 VERIFIED |
| `D1-FRAUD-006` | Tumor Biology 2017: 107 retractions, fake peer review | CONFIRMED | HIGH | — |
| `D1-FRAUD-007` | ML screen flags 9.87% of cancer papers; ~30% false positives | SUPPORTED | HIGH | — |
| `D1-FRAUD-010` | Fraud stated in 28.4% of retractions, error in 24.2% | SUPPORTED | HIGH | — |
| **Treatment effectiveness** | | | | |
| `C1-LTR-001` | CheckMate 067: 5y OS 52% / 44% / 26% (combo / nivo / ipi) | SUPPORTED | HIGH | G5 V23 VERIFIED |
| `C1-LTR-002` | KEYNOTE-024: 5y OS 31.9% vs 16.3% | SUPPORTED | HIGH | — |
| `C1-LTR-003` | ADAURA: 24m DFS 52%→89% (HR 0.20); 5y OS 78%→88% (HR 0.49) | SUPPORTED | HIGH | G5 V24 VERIFIED |
| `C1-LTR-004` | ZUMA-1: 83% ORR, 58% CR (single arm) | CONFIRMED | MEDIUM | — |
| `C1-LTR-005` | HERA: DFS HR 0.76, OS HR 0.74 at 10 years | SUPPORTED | HIGH | — |
| `C1-LTR-006` | E2100: PFS 11.8 vs 5.9 months, no OS gain | CONFIRMED | HIGH | — |
| `C1-LTR-007` | RTOG 0825: PFS gain, OS HR 1.13, worse QoL | CONFIRMED | HIGH | G5 V25 VERIFIED |
| `C1-LTR-011` | 35% of 68 EMA indications with OS gain; median 2.7 months; 49% uncertain at 5.4y | SUPPORTED | HIGH | G5 V21 VERIFIED |
| `C1-LTR-012` | Chemotherapy is curative in testicular cancer, Hodgkin, childhood ALL | CONFIRMED | HIGH | — |
| `C3-LTR-001`/`002` | Phase I → approval: 5.1% (industry) / 3.4% (independent) | CONFIRMED | HIGH | — |
| `C3-LTR-003`/`004` | Amgen reproduced 6/53; replication effects 85% smaller | CONFIRMED | HIGH | — |
| `C3-LTR-007` | mRNA vaccine phase 2b: RFS HR 0.561, p=0.053 | CONFIRMED | HIGH | — |
| `C3-LTR-011` | Magrolimab failed both phase 3 trials | CONFIRMED | HIGH | — |
| `C1-LTR-009`/`010` | 4.90% benefit from genome-targeted therapy; 12.46% respond to checkpoint inhibitors (2018) | SUPPORTED | MEDIUM | G5 V22 PARTIAL (corrected) |
| **Suppression / overlooked** | | | | |
| `E1-LTR-001` | CAPP2: aspirin, Lynch syndrome, CRC HR 0.65, no industry sponsor | CONFIRMED | HIGH | G5 V20 VERIFIED |
| `E1-LTR-002`/`003`/`004` | Three phase 2 → phase 3 failures (selumetinib, bevacizumab GBM, nivolumab GBM) | CONFIRMED | HIGH | — |
| `E1-LTR-005` | Burzynski antineoplastons: "suppressed cure" claim contradicted by the record | DISPROVEN | HIGH | — |
| `E1-LTR-008` | Laetrile: no benefit, cyanide toxicity, unanimous Supreme Court | DISPROVEN | HIGH | — |
| `E1-LTR-009` | DCA: only phase I/II, no phase III | DISPROVEN | MEDIUM | — |
| `B1-LTR-008` | No record found of a sponsor refusing to publish | UNRESOLVED | MEDIUM | — |
| **Public funding** | | | | |
| `F1-PUB-001` | NCI FY2025 $7.224bn / FY2026 $7.352bn = 14.9% / 15.0% of NIH | CONFIRMED | HIGH | G2 V9 VERIFIED |
| `F1-PUB-002` | Industry oncology R&D >$80bn/yr ≈ 11:1 vs NCI | SUPPORTED | MEDIUM | — |
| `F1-PUB-003` | NIH-linked publications for all 210 NMEs 2010–2016 (targets, not drugs) | SUPPORTED | MEDIUM | G3 V11 PARTIAL (corrected) |
| `F1-PUB-005` | NIH exclusive Kite licence (2015) to CD19 CAR patent family | SUPPORTED | MEDIUM | — |
| `F1-PUB-006` | Xtandi march-in refused 21 Mar 2023 and 5 Feb 2024 | CONFIRMED | HIGH | G3 V12 VERIFIED |
| `F1-PUB-007` | NIH-derived patents protect exclusivity for 34 of 313 drugs (0.59% of cost) | SUPPORTED | MEDIUM | — |
| `F1-PUB-008` | Kymriah $475,000 after >$200m NIH-funded research (commentary) | SUPPORTED | MEDIUM | — |
| `E1-LTR-012` | Myriad: isolated DNA not patent-eligible (SCOTUS 2013) | CONFIRMED | HIGH | — |
