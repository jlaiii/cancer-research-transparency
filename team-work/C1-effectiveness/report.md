# C1 — Cancer treatment effectiveness: what the human trial evidence actually shows

**Lane:** C1-effectiveness. **Date:** 2026-12-31. **Method:** primary trial publications only (NEJM, Lancet, JCO, Blood, BMJ, JAMA Oncology, Neuro-Oncology, NCI PDQ). Every number below was read from the indexed abstract of the cited paper via Europe PMC, with DOI and PMID recorded in `sources.md`; ClinicalTrials.gov was used only to confirm sponsor of record and NCT number. No news coverage was used as evidence. No laboratory or animal finding is presented as a human treatment result. All figures are abstract-level — full texts (tables, supplementary appendices, funding statements) were not retrieved.

---

## 1. Five landmark positive results, with effect sizes

| Modality / setting | Trial | Absolute benefit | Hazard ratio | Follow-up | DOI |
|---|---|---|---|---|---|
| Checkpoint combination, advanced melanoma | CheckMate 067 (nivo+ipi vs ipi) | 5-y OS **52% vs 26%** (26 pp; NNT ≈ 3.8); median OS not reached vs 19.9 mo | OS HR **0.52** | ≥60 mo | 10.1056/NEJMoa1910836 [S1] |
| Checkpoint monotherapy, first-line NSCLC, PD-L1 ≥50% | KEYNOTE-024 | 5-y OS **31.9% vs 16.3%** (15.6 pp; NNT ≈ 6.4); median OS 26.3 vs 13.4 mo | OS HR **0.62** (0.48–0.81) | median 59.9 mo | 10.1200/JCO.21.00174 [S2] |
| Adjuvant osimertinib, resected EGFR-mutant NSCLC | ADAURA | Stage II–IIIA: 5-y OS **85% vs 73%** (12 pp; NNT ≈ 8.3); overall 88% vs 78%. 24-mo DFS **90% vs 44%** (46 pp; NNT ≈ 2.2) | DFS HR **0.17**; OS HR **0.49** | 5-y OS; 24-mo DFS | 10.1056/NEJMoa2027071 [S4]; 10.1056/NEJMoa2304594 [S3] |
| CD19 CAR-T, refractory large B-cell lymphoma | ZUMA-1 | ORR 83%, CR 58%; **5-y OS 42.6%**, median OS 25.8 mo; 31% of responses ongoing at median 63.1 mo | none (single-arm) | median 63.1 mo | 10.1182/blood.2022018893 [S5] |
| Adjuvant trastuzumab, HER2+ early breast cancer | HERA (1 y vs observation) | 10-y DFS **69% vs 63%** (6 pp; NNT ≈ 17); 52% of observation arm crossed over to trastuzumab | DFS HR **0.76**; death HR **0.74** | median 11 y | 10.1016/S0140-6736(16)32616-2 [S7] |

Reading the table carefully is the point of this lane. The two biggest absolute gains (melanoma, osimertinib DFS) come from selected populations and, for ADAURA, from a **disease-free survival** endpoint in a trial where the control arm relapsed quickly (56% of stage II–IIIA placebo patients had a recurrence or died within 24 months). The smallest absolute gain — trastuzumab, one of the most celebrated targeted drugs in oncology — is **6 percentage points of DFS at 10 years**, with an OS hazard ratio of 0.74 that is itself diluted because half the control arm received trastuzumab off-protocol [S7]. Both statements are true at once: large relative risk reductions and modest absolute gains. Two years of adjuvant trastuzumab gave no extra benefit over one year (DFS HR 1.02, 0.89–1.17) [S7].

**Caveats that belong with these numbers.** CheckMate 067's comparator was ipilimumab, not chemotherapy, so it measures incremental benefit *within* checkpoint inhibition [S1]. ZUMA-1 is a single-arm registrational trial of 101 treated patients with no randomised control; its 42.6% five-year OS cannot by itself separate drug effect from selection [S5]. The independent, real-world US Lymphoma CAR T Consortium cohort (275 infused patients, median follow-up 58 months) reports 5-year PFS 29% and 5-year OS 40%, but also **16.2% five-year non-relapse mortality** and second malignancies in 9% — the "curative potential" framing is qualified by late harm [S6].

## 2. Where chemotherapy is genuinely curative

This is the part of oncology that the PFS/OS debate usually ignores, and the cure rates are not marginal.

- **Testicular germ-cell tumours.** NCI's PDQ summary: "For patients with seminomas (all stages combined), the cure rate exceeds 90%. For patients with low-stage seminomas or nonseminomas, the cure rate approaches 100%" [S16]. A 2023 review puts it at ">95% cure rate in all patients and about 90% cure rate in patients with metastatic disease" [S23].
- **Hodgkin lymphoma.** NCI PDQ: "Up to 90% of all newly diagnosed patients with HL can be cured with combination chemotherapy and/or radiation therapy" [S17]. Long-term trial data show radiotherapy alone cured >80% of pathological stage IA–IIA disease [S18] — i.e. this is a pre-targeted-therapy achievement.
- **Childhood acute lymphoblastic leukaemia.** NCI PDQ: 5-year survival "increased … from 60% to approximately 90% for children younger than 15 years, and from 28% to more than 75% for adolescents aged 15 to 19 years" between 1975 and 2020 [S19]. Five-year survival is a proxy for cure in paediatric ALL; the 2025 NEJM blinatumomab trial describes "a high overall cure rate" as the baseline against which it tested adding immunotherapy [S24].

The era matters and is the strongest argument against the "nothing works / hidden cure" framing: these cure rates were achieved with cytotoxic chemotherapy, surgery and radiotherapy, over decades, in public and academic trials. Conversely, the disease sites where chemotherapy is *not* curative (metastatic solid tumours of epithelial origin) are exactly where the marginal months described below dominate.

## 3. Endpoints: PFS gain without OS gain, and quality of life that did not improve

**PFS without OS — three trials, one drug class.** All three are bevacizumab in settings where it was used on the strength of progression-based endpoints.

1. **E2100**, metastatic breast cancer, n=722. PFS **11.8 vs 5.9 months** (HR 0.60, P<0.001); objective response 36.9% vs 21.2%; overall survival **26.7 vs 25.2 months, HR 0.88, P=0.16** — no significant OS gain. Grade 3–4 hypertension 14.8% vs 0%. The authors' own conclusion: "prolongs progression-free survival, but not overall survival" [S8].
2. **RTOG 0825**, newly diagnosed glioblastoma, n=637. PFS **10.7 vs 7.3 months** (HR 0.79, missed its prespecified target); OS **15.7 vs 16.1 months, HR 1.13** — numerically worse. The paper also reports "an increased symptom burden, a worse quality of life, and a decline in neurocognitive function" in the bevacizumab arm [S9].
3. **EORTC 26101**, progressive glioblastoma, n=437. PFS **4.2 vs 1.5 months** (HR 0.49, P<0.001); OS **9.1 vs 8.6 months, HR 0.95, P=0.65**; grade 3–5 adverse events 63.6% vs 38.1% [S11].

**Quality of life measured, no improvement.**

- **RTOG 0825** patient-reported outcomes (508 patients, EORTC QLQ-C30/BN20, MDASI-BT): no between-arm difference in *time to deterioration*, but at weeks 22, 34 and 46 bevacizumab-treated patients had **greater worsening** on neurocognitive tests and on patient-reported cognitive, communication, social-function, motor-symptom, general-symptom and interference scales [S10].
- **EORTC 26101** HRQoL substudy (402 of 437 with baseline assessment): no difference on predefined scales at the last assessment up to week 36, except **social functioning clinically lower** in the combination arm (mean 66.0 vs 81.0, p=0.001); median time to HRQoL deterioration **13.0 vs 12.9 weeks**; longer deterioration-free survival (12.4 vs 6.7 weeks) merely tracked the PFS gain [S12]. Note this is "no worse and no better" — the drug bought 2.7 months of scan stability with no gain in how patients felt.
- **E2100** HRQL substudy (670 patients, FACT-B): **"No differences were observed between treatment arms on FACT-B total scores"** at 4 and 8 cycles; breast-cancer-specific concerns improved modestly [S22].

That is three independent randomised cohorts in which a progression-based gain was explicitly *not* matched by a quality-of-life gain; in one it was matched by net harm. This is the concrete meaning of "separating endpoints": a PFS hazard ratio of 0.49 and an OS hazard ratio of 0.95 describe the same trial [S11].

## 4. How many patients actually benefit

Two retrospective cross-sectional studies by Haslam, Prasad and colleagues quantified this from FDA labels and genomic-aberration prevalence.

- **Genome-driven oncology (2006–Jan 2018, 31 drugs / 38 indications).** Patients *eligible* for genome-targeted therapy rose from 5.09% (2006) to **8.33%** (2018); the share estimated to **benefit** rose from 0.70% to **4.90%**. Broader "genome-informed" therapy: 15.44% eligible, **6.62%** benefiting in 2018. Median objective response rate across genome-informed indications was 54%, median duration of response 29.5 months. The authors' conclusion: "these drugs have helped a minority of patients with advanced cancer" [S13].
- **Checkpoint inhibitors (2011–Aug 2018, 6 drugs / 14 indications).** Eligible patients rose from 1.54% (2011) to **43.63%** (2018); estimated **responders** rose from 0.14% to **12.46%** in 2018 [S14].

Interpretation guardrails: "benefit" in both papers is a modelled estimate — eligibility prevalence multiplied by label response rates — not a cohort followed prospectively, and the figures describe the advanced/metastatic population for the year of analysis. The direction is nonetheless clear and robust: **even for the most heralded precision-oncology drugs, roughly 1 in 8 of all US advanced-cancer patients responded to checkpoint inhibitors, and roughly 1 in 15 to genome-targeted agents, as of 2018.** The eligible population has grown since; no equivalent later estimate was verified here (see `notes.md`).

## 5. Durability, and what it is compared with

Five-year survival on immunotherapy is real and was unseen in these diseases two decades ago: **52%** (nivo+ipi) and 44% (nivo) at 5 years in advanced melanoma versus 26% on ipilimumab [S1]; **31.9% vs 16.3%** at 5 years in first-line PD-L1-high NSCLC versus platinum chemotherapy in the same randomised trial [S2]. KEYNOTE-024 also quantifies the plateau: of 39 patients who completed 35 cycles (~2 years), **82.1% were still alive at ~5 years** [S2]. That trial is the cleanest chemo-controlled 5-year comparison in this lane, because the chemotherapy arm is randomisation-internal rather than a historical series; a caveat is that **66% of the chemotherapy arm received subsequent anti-PD-1/PD-L1 therapy**, which biases late chemo-arm survival upward and therefore makes the 15.6-point gap a conservative estimate of first-line immunotherapy's benefit.

For melanoma the comparator in the trial was ipilimumab, not chemotherapy, so a chemotherapy-era 5-year figure for advanced melanoma could not be verified from a primary source in this lane; that specific historical claim is left UNVERIFIED rather than quoted from memory.

## 6. The size of the average gain

The best peer-reviewed estimate located is Davis and colleagues' EMA cohort (48 cancer drugs, 68 indications approved 2009–2013) [S15]:

- Significant overall-survival prolongation at approval in **24 of 68 indications (35%)**; magnitude **1.0 to 5.8 months, median 2.7 months**.
- Quality-of-life improvement at approval in **7 of 68 (10%)**.
- 8 indications (12%) approved on single-arm studies.
- After a median 5.4 years of follow-up, **35 of 68 (51%)** had shown significant improvement in survival *or* quality of life; **33 (49%) remained uncertain**.
- Of 23 indications with a scorable survival benefit, ESMO-MCBS rated **11 (48%)** clinically meaningful.

So the centre of the distribution for a new oncology indication is a **median 2.7-month survival gain, with half of indications showing no demonstrated survival or QoL benefit at a minimum of 3.3 years after approval.** The same source's finding that only 10% of indications had a QoL improvement is the aggregate counterpart to the three individual trials in section 3.

## 7. What this lane does and does not establish

- It does **not** support the claim that cancer treatments do not work. Checkpoint inhibition in melanoma and PD-L1-high NSCLC, adjuvant osimertinib, CD19 CAR-T in refractory LBCL, adjuvant trastuzumab, and above all curative cisplatin-based chemotherapy in testicular cancer and combination chemotherapy in childhood ALL produce large, reproducible, human-trial-documented benefits [S1–S7, S16–S19].
- It **does** support the claim that the average systemic-therapy indication adds months, not years, and that surrogate endpoints frequently do not translate: median 2.7 months, only 35% with a survival gain at approval, and three randomised trials here where PFS improved while OS and/or QoL did not [S8–S12, S15].
- It shows the share of advanced-cancer patients actually benefiting from precision drugs is a minority (4.9% genome-targeted; 12.5% checkpoint inhibitors, 2018 estimates) [S13, S14].
- Trial sponsorship is concentrated in industry: sponsors of record for the trials in section 1 are Bristol-Myers Squibb (NCT01844505), Merck (KEYNOTE-024, NCT02142738), AstraZeneca (ADAURA, NCT02511106) and Kite/Gilead (ZUMA-1, NCT02348216) [S2, S20, S21, S25]. That is a funding fact, not by itself evidence of a distorted result; the effect sizes above are what the sponsoring companies' own trials reported, and they are large.
- Nothing in this lane supports deliberate suppression or a hidden cure. It also cannot adjudicate publication bias from within published trials — that is B1/B2 territory.

**Bottom line.** The evidence is bimodal, not uniform. A small number of settings — checkpoint inhibition in a subset of melanoma and PD-L1-high lung cancer, adjuvant osimertinib in EGFR-mutant resected disease, CD19 CAR-T in refractory lymphoma, adjuvant trastuzumab, and cytotoxic chemotherapy in germ-cell tumours, Hodgkin lymphoma and childhood ALL — deliver large absolute gains or cures, documented in randomised or registrational trials. The median new oncology indication, by contrast, adds 2.7 months of median survival, and in the trials examined here PFS gains repeatedly failed to become OS or quality-of-life gains.
