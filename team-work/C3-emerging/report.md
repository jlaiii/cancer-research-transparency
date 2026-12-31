# C3 — Emerging treatments and the translation gap

**How often does promising cancer biology reach patients, and what is the evidence for the newer modalities?**

## Summary

Two things are true at once, and both are well documented. Most optimistic cancer-biology findings do not survive the trip to patients: a cancer programme entering Phase I has roughly a 1-in-20 chance of approval [S2][S3], and independent attempts to reproduce landmark preclinical papers succeed about 11–40% of the time depending on how strictly "reproduce" is defined [S6][S7]. But the same literature also shows that when a drug hits a dominant, well-chosen target in a selected patient group, the effect can be very large [S10]. The failures are mostly failures of biology and of evidence quality — not of suppression — and the newer modalities of 2024–2026 are, with one or two exceptions, still at phase 1–2.

## 1. Clinical development success rates

The standard reference is Hay and colleagues' 2014 Nature Biotechnology analysis, built on the BioMedTracker database and co-authored with the Biotechnology Industry Organization [S1]. The companion 2016 report covering 2006–2015 gives the numbers the field quotes: across 7,455 development programmes, the likelihood of approval from Phase I was **9.6% overall and 11.9% outside oncology**; of the 14 major disease areas, **oncology was lowest at 5.1%** and haematology highest at 26.1% [S2]. So a cancer programme entering first-in-human testing had about half the chance of a non-cancer programme, and roughly one chance in twenty of reaching approval. The 2014 paper itself is behind a cookie-walled Nature page; I confirmed its metadata and DOI (10.1038/nbt.2786) through Crossref/OpenAlex/PubMed and took the percentages from the same series' downloadable reports [S1][S2].

The series' own 2021 update (2011–2020, 12,728 phase transitions) reports overall approval from Phase I at **7.9%** and oncology at **5.3%** — but here oncology is no longer last (urology, 3.6%, is lower), and the aggregate hides a large internal spread: **immuno-oncology 12.4%** and biomarker-preselected programmes **15.9%** against 5.3% for oncology overall [S3].

An independent academic estimate by Wong, Siah and Lo used 406,038 trial entries covering 21,143 compounds from 2000–2015, avoiding industry-curated data, and found oncology success from Phase I to approval of **3.4% versus the 5.1% industry figure** [S4]. They also found the annual oncology rate swinging wildly — 1.7% (2012), 2.5% (2014), 8.3% (2015) — and confirmed that biomarker-based patient selection raises success. The paper needed a published erratum [S5], and the authors themselves caution that single-year figures on small denominators are unstable. Confidence in the 3–5% range is high; confidence in any one decimal place is not.

## 2. Preclinical reproducibility

Begley and Ellis (2012), writing as Amgen scientists in Nature, reported that Amgen had tried to confirm published findings behind 53 papers deliberately selected as "landmark" studies; **scientific findings were confirmed in only 6 (11%)** [S6]. They also passed on Bayer HealthCare's experience, where **only about 25%** of published preclinical target-validation studies could be validated to the point where the project could continue [S20][S6]. These were cell and animal experiments — not human treatments — and the authors were explicit that some failures might reflect technical differences, and that the original investigators were "competent, well-meaning scientists".

The systematic follow-up is the **Reproducibility Project: Cancer Biology**: 50 experiments from 23 high-impact papers (2010–2012), pre-registered, yielding 158 testable effects. The median replication effect size was **85% smaller** than the original, 92% of replication effects were smaller, and only **40% of positive effects (39/97)** met replication criteria on at least three of five measures [S7]. The authors' own caveat matters and should be repeated: a failed replication does not by itself disconfirm a finding. Both studies describe a *reliability* problem in cell and animal work, not deliberate fraud.

## 3. Does animal work predict human efficacy?

**There is no reliable single number.** The only systematic survey I could verify — Leenaars and colleagues' 2019 scoping review of 121 references — found reported animal-to-human translational success rates spanning **0% to 100%**, judged the risk of bias in those studies high, and concluded the cumulative evidence "is insufficient" for a reliable estimate [S19]. I record this as UNRESOLVED rather than quoting a favourite percentage from a review.

What *is* defensible is a ceiling derived from attrition: every one of the 5.1% (or 3.4%) of oncology programmes that reach approval first passed through animal testing, so **at most ~5% of animal-supported oncology programmes reach approval** [S2][S4]. That is an upper bound on predictive success, not a concordance rate.

## 4. Precision oncology: reach versus benefit

Marquart, Chen and Prasad modelled the US advanced-cancer population against FDA biomarker-defined indications. In 2018, **8.33%** of patients were eligible for genome-targeted therapy and **4.90%** were estimated to benefit; under the broader "genome-informed" definition, **15.44% eligible and 6.62% benefiting** [S8]. Crucially, among the biomarker-selected patients who did receive these drugs, the median response rate was **54%** with median duration of response **29.5 months** — the drugs work reasonably well in the small population they reach. (C1 carries the Haslam/Prasad checkpoint-inhibitor figures [S9]; I have not duplicated them.)

The counter-example is **BRAF-mutant melanoma**. BRIM-3 randomised 675 patients to vemurafenib or dacarbazine: **response rate 48% vs 5%**, 6-month overall survival 84% vs 64%, a **63% reduction in the risk of death**, stopped early for benefit [S10]. That is as large as many chemotherapy effects. The honest reading is not "precision oncology fails" but "precision oncology is bimodal": where a tumour has one dominant, druggable driver, the effect is big; where it is treated as a general strategy applied to unselected patients, the denominator swamps the benefit.

## 5. Emerging modalities circa 2025–26: what phase, what result

**mRNA cancer vaccines.** The lead asset is mRNA-4157/V940 (intismeran autogene) plus pembrolizumab. KEYNOTE-942 randomised **157** resected high-risk melanoma patients (phase 2b, open-label, Moderna/Merck-funded): recurrence-free survival **HR 0.561 (95% CI 0.309–1.017), two-sided p = 0.053**; 18-month RFS 79% vs 62%; grade ≥3 treatment-related adverse events 25% vs 18% [S11]. That is a positive trend that **missed conventional significance**, in a sponsor-run phase 2b. The phase 3 successor (NCT05933577) is active-not-recruiting with a primary completion date of October 2029 and no results posted [S12]. As of this writing there is no phase 3 mRNA cancer vaccine efficacy result.

**Neoantigen vaccines.** Individualised mRNA neoantigen vaccines *are* mRNA cancer vaccines; the same KEYNOTE-942 result applies. The notable early-phase proof of mechanism is autogene cevumeran in resected pancreatic ductal adenocarcinoma: a **phase 1** trial of **16 patients** in which **8 of 16** developed high-magnitude neoantigen-specific T cells, and responders had longer recurrence-free survival at 18 months (not reached vs 13.4 months, p = 0.003) [S21]. Non-randomised, 16 patients, correlative endpoint — a hypothesis, not a treatment effect.

**Bispecific antibodies.** The clearest solid-tumour win is tarlatamab (DLL3 × CD3) in relapsed extensive-stage small-cell lung cancer: FDA **accelerated approval on 16 May 2024** based on 99 patients in phase 2 DeLLphi-301 (NCT05060016), **ORR 40% (95% CI 31–51), median DOR 9.7 months** [S13]. Accelerated approval on a single arm is a provisional status that requires a confirmatory trial; it is not proof of survival benefit.

**CAR-T in solid tumours.** No CAR-T has a randomised phase 3 result in a solid tumour that I could find. The first engineered T-cell therapy approved for a solid tumour, on 2 August 2024, is afamitresgene autoleucel — a **MAGE-A4 TCR-T**, not a CAR-T, for synovial sarcoma, on **44 infused patients: ORR 43.2% (95% CI 28.4–59.0), median DOR 6 months**, with a boxed warning for serious or fatal cytokine release syndrome [S14]. Solid-tumour CAR-T remains phase 1–2; absence of a phase 3 result is an absence of evidence, not proof none exists.

**ctDNA / minimal residual disease.** This is the modality with the best randomised evidence, and even it does not show a survival benefit. DYNAMIC randomised 455 stage II colon cancer patients: chemotherapy was given to **15% vs 28%**, and 2-year recurrence-free survival was **93.5% vs 92.4%** (non-inferior, margin −8.5 points) [S15]. It shows ctDNA can safely spare chemotherapy; it does not show that acting on ctDNA improves survival, which DYNAMIC-III and other phase 3 trials are still testing.

## 6. A treatment promoted on early data that failed in a human trial

**Magrolimab (anti-CD47)** is the cleanest documented case, and it is a case of failed biology, not misconduct. Anti-CD47 blockade was promoted on mouse xenograft work on the "don't eat me" signal and on a single-arm phase 1b in MDS. In the phase 3 **ENHANCE** trial (539 patients), magrolimab plus azacitidine gave **CR 21.3% vs 23.6%** and **median OS 15.9 vs 18.6 months (HR 1.203, p = 0.13)**, with **fatal adverse events 15.2% vs 9.8%** [S16]. **ENHANCE-2** in TP53-mutant AML gave median OS **4.4 vs 6.6 months (HR 1.132)** and was stopped for futility at interim analysis [S17]. Both registry records say **TERMINATED**, ENHANCE "discontinued due to futility based on a planned analysis" [S18]. I found **no retraction or correction** of the underlying preclinical CD47 papers; the drug simply did not work in two phase 3 settings, and the CD47 hypothesis continues to be tested elsewhere.

## What this lane concludes

- Attrition is real and large: roughly a 3–5% Phase I-to-approval rate for oncology, worst of the major disease areas by the industry's own count. That is a quantitative statement about how rarely early promise becomes an approved drug.
- The preclinical literature that feeds that pipeline is unreliable at a measurable rate (11% confirmed by Amgen; 40% of positive effects replicated in a pre-registered programme), which is a *methodological* problem, not evidence of suppression.
- No honest single number exists for "how often animal results predict human results"; quotes of a fixed percentage should be treated with suspicion.
- Where precision oncology hits a dominant driver, effects are large (BRAF melanoma, ORR 48% vs 5%); the aggregate reach remains a minority of patients.
- All five "emerging modality" stories of 2024–26 are earlier than public discussion implies: one randomised phase 2b that missed p<0.05 (mRNA vaccine), two single-arm accelerated approvals on 44–99 patients (bispecific, TCR-T), one randomised non-inferiority chemotherapy-sparing result with no survival gain (ctDNA), and phase 1 immunogenicity data (neoantigen vaccines). None of these should be described as proven human treatments.
