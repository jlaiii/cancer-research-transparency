# G5 verification — what treatments actually do (V20–V25)

Verifier: Team G, wave 2. Independent re-derivation from primary records only; the originating
lane's report was not used as evidence. Records accessed 2026-12-31 via PubMed E-utilities
(efetch, MEDLINE abstract records) and the Europe PMC REST API (`resultType=core`). Publisher
pages were not relied on; PMIDs/DOIs are given so each quote can be re-checked against the
indexed abstract of record. All six claims are claims about what a published abstract reports, so
the abstract is the appropriate primary record; full-text-only details are flagged as such.

Summary: **5 VERIFIED, 1 PARTIALLY-VERIFIED (V22), 0 NOT-VERIFIED, 0 CONTRADICTED**.

---

### V20 — CAPP2, aspirin in Lynch syndrome
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: Lancet 2020;395(10236):1855-1865, doi:10.1016/S0140-6736(20)30366-4,
  PMID 32534647 — "Cancer prevention with aspirin in hereditary colorectal cancer (Lynch
  syndrome), 10-year follow-up and registry-based 20-year data in the CAPP2 study: a double-blind,
  randomised, placebo-controlled trial" (Europe PMC abstract, accessed 2026-12-31)
- what the record says: "861 patients from 43 international centres worldwide … were randomly
  assigned to receive 600 mg aspirin daily or placebo" (427 aspirin / 434 placebo); "40 (9%) of 427
  participants who received aspirin developed colorectal cancer compared with 58 (13%) of 434 who
  received placebo. Intention-to-treat Cox proportional hazards analysis revealed a significantly
  reduced hazard ratio (HR) of 0·65 (95% CI 0·43-0·97; p=0·035)"; "followed for a mean of 10 years
  approximating 8500 person-years"; "Funding: Cancer Research UK, European Union, MRC, NIHR, Bayer
  Pharma AG, Barbour Foundation."
- what is wrong or overstated in the claim: nothing material. Two small imprecisions: (1) the
  funding list omits the Barbour Foundation; (2) "took aspirin 600 mg/day for two years" is the
  intervention period, not the follow-up — the trial randomised 861 of 937 eligible patients who
  had commenced treatment, and the reported outcome is over a mean 10-year follow-up (up to 20
  years for English/Finnish/Welsh participants). Note for the lane's test prompt: the design is
  **double-blind, placebo-controlled**, not open-label — there is no open-label caveat to raise.
- corrections / updates found: none for these numbers. A later trial, CaPP3 (Lancet Gastroenterol
  Hepatol 2026, doi:10.1016/S2468-1253(26)00114-7, PMID 42425127), reports 100 mg and 300 mg daily
  non-inferior to 600 mg for new Lynch-syndrome cancers, so 600 mg is no longer the dose the field
  recommends; this affects the dose, not the CAPP2 result.
- alternative explanation: the effect is driven by the per-protocol group — per-protocol (n=509 who
  completed 2 years) HR 0.56 (0.34–0.91) vs ITT 0.65 (0.43–0.97), and the trial was not powered for
  the ITT subgroup that stopped early. The benefit is colorectal-cancer-specific: "Non-colorectal
  Lynch syndrome cancers … 36 vs 36 … no effect", and all-Lynch-cancers ITT was not significant
  (per-protocol HR 0.63, 0.43–0.92). Absolute risk fell 13%→9%, i.e. ~4 fewer CRC per 100 people over
  10 years, against 600 mg/day aspirin's bleeding risk (adverse events in the 2-year intervention
  phase were "similar" between arms). A tiny p value (0.035) on a secondary-style 10-year analysis
  is a fragile basis for a population recommendation.
- suggested corrected claim text: "In the double-blind, placebo-controlled CAPP2 trial, 861 people
  with Lynch syndrome were randomised to aspirin 600 mg/day or placebo for a mean of ~2 years and
  followed for a mean of 10 years; colorectal cancer occurred in 40/427 vs 58/434 (ITT HR 0.65,
  95% CI 0.43–0.97, p=0.035; per-protocol HR 0.56). Non-colorectal Lynch cancers showed no effect.
  Funded by Cancer Research UK, EU, MRC, NIHR, Bayer Pharma AG and the Barbour Foundation."

### V21 — Davis et al., survival gain at approval
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: BMJ 2017;359:j4530, doi:10.1136/bmj.j4530, PMID 28978555 (Europe PMC
  abstract, accessed 2026-12-31)
- what the record says: "From 2009 to 2013, the EMA approved the use of 48 cancer drugs for 68
  indications … At the time of market approval, there was significant prolongation of survival in
  24 of the 68 (35%). The magnitude of the benefit on overall survival ranged from 1.0 to 5.8
  months (median 2.7 months)." "Of the 68 cancer indications with EMA approval, and with a median of
  5.4 years' follow-up (minimum 3.3 years, maximum 8.1 years), only 35 (51%) had shown a significant
  improvement in survival or quality of life, while 33 (49%) remained uncertain."
- what is wrong or overstated in the claim: nothing. Each number matches to the same precision.
  One framing point: "still uncertain" is the authors' word for "no conclusive evidence", and the
  51% that did show something counts survival **or** quality of life — only 24/68 (35%) had a
  survival gain at approval. The claim as written does not conflate these.
- corrections / updates found: no correction or retraction found in PubMed/Europe PMC. The paper
  has multiple comments (BMJ j4528; Nature 2018;556:151) but no numeric revision. The design is a
  retrospective cohort of EMA approvals 2009–2013 with ≥3.3 years of follow-up; later approvals and
  newer surrogate-endpoint pathways are outside its scope.
- alternative explanation: the "uncertain" 49% is not evidence of no benefit — it is absence of
  mature randomised OS/QoL data, and many of those indications were approved on single-arm or
  surrogate endpoints (8/68, 12%, on a single-arm study). The 35% figure is also generous: of 23
  scoreable survival gains, only 11/23 (48%) reached the ESMO-MCBS "clinically meaningful"
  threshold, so "significant prolongation of survival" overstates clinical value. Trials with
  crossover also bias OS against the experimental arm.
- suggested corrected claim text: "Davis et al. (BMJ 2017) found that of 68 cancer indications
  approved by the EMA in 2009–13, 24 (35%) had a significant overall-survival gain at approval,
  median 2.7 months (range 1.0–5.8); after a median 5.4 years' follow-up, 33 (49%) still had no
  conclusive evidence of a survival or quality-of-life benefit, and only 11 of 23 scoreable
  survival gains were judged clinically meaningful."

### V22 — how many patients benefit from precision oncology
- verdict: PARTIALLY-VERIFIED
- confidence: HIGH
- primary record checked: (a) JAMA Oncol 2018;4(8):1093-1098, doi:10.1001/jamaoncol.2018.1660,
  PMID 29710180 — Marquart J, Chen EY, Prasad V, "Estimation of the Percentage of US Patients With
  Cancer Who Benefit From Genome-Driven Oncology"; (b) JAMA Netw Open 2019;2(5):e192535,
  doi:10.1001/jamanetworkopen.2019.2535, PMID 31050774 — Haslam A, Prasad V, "Estimation of the
  Percentage of US Patients With Cancer Who Are Eligible for and Respond to Checkpoint Inhibitor
  Immunotherapy Drugs" (Europe PMC, accessed 2026-12-31)
- what the record says: (a) "genome-targeted therapy … in 2018, it had increased to 4.90% (95% CI,
  4.85%-4.95%)"; eligible "50 811 of 609 640, or 8.33%"; 31 drugs, 38 indications, approvals Jan 2006
  – Jan 2018. (b) "eligible … 43.63% (95% CI, 43.51%-43.75%) in 2018"; "By 2018, the estimated
  percentage of responders increased to 12.46% (95% CI, 12.37%-12.54%)"; six checkpoint inhibitors,
  14 indications, Mar 2011 – Aug 2018.
- what is wrong or overstated in the claim: the numbers are right, the attribution is wrong. The
  4.90%/8.33% genome-targeted paper is **Marquart, Chen & Prasad, JAMA Oncology 2018**, not
  "Haslam & Prasad"; the checkpoint paper is **Haslam & Prasad, JAMA Network Open 2019** (not 2018,
  and not JAMA Oncology). Both were cross-sectional estimates of the *entire* US population with
  advanced/metastatic cancer in a given year, not of treated patients or of trial-eligible patients:
  "benefited" = estimated responders, computed by multiplying population prevalence of the
  biomarker by the response rate printed on the drug label — it is not durable clinical benefit and
  is not measured in patients.
- corrections / updates found: an erratum exists for (a) — JAMA Oncol 2018;4(10):1439,
  doi:10.1001/jamaoncol.2018.4091 — but it is titled "Missing Conflict of Interest Disclosure" and
  does not change any number. No correction for (b).
- alternative explanation: the percentages move with the approval calendar — the checkpoint analysis
  spans six drugs and 14 indications approved March 2011–August 2018, so 12.46% is a snapshot of
  FDA label expansion as of that year, not a stable property of immunotherapy. The
  denominator (all patients with advanced cancer, including those too frail for any treatment) makes
  both figures population ceilings, not per-patient chances. Later approvals (2019–2024) have
  expanded eligibility well beyond these 2018 snapshots; no single later re-estimate was verified
  here, so the claim should be labelled as a 2018 snapshot.
- suggested corrected claim text: "Two 2018 cross-sectional FDA-label analyses estimated that, of
  all US patients with advanced cancer in 2018, 4.90% would benefit from genome-targeted therapy
  (8.33% eligible; Marquart, Chen & Prasad, JAMA Oncol 2018) and 12.46% would respond to checkpoint
  inhibitors (43.63% eligible; Haslam & Prasad, JAMA Netw Open 2019) — model-based estimates from
  label response rates, not observed outcomes, and specific to the 2018 approval landscape."

### V23 — CheckMate 067
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: N Engl J Med 2019;381(16):1535-1546, doi:10.1056/NEJMoa1910836,
  PMID 31562797 — Larkin J et al., "Five-Year Survival with Combined Nivolumab and Ipilimumab in
  Advanced Melanoma" (PubMed abstract, accessed 2026-12-31)
- what the record says: "At a minimum follow-up of 60 months … Overall survival at 5 years was 52%
  in the nivolumab-plus-ipilimumab group and 44% in the nivolumab group, as compared with 26% in the
  ipilimumab group" (HR for death vs ipilimumab 0.52 for the combination, 0.63 for nivolumab;
  median OS not reached vs 36.9 vs 19.9 months).
- what is wrong or overstated in the claim: nothing in the cited comparison. Two omissions: the
  trial has a third arm (nivolumab monotherapy, 44% at 5 years), and the claim says "advanced
  melanoma" without noting the capsule "previously untreated, unresectable stage III/IV" and n=945
  randomised 1:1:1. The claim is an accurate two-arm comparison of a three-arm trial; it is not
  wrong, but it hides that single-agent nivolumab also beat ipilimumab.
- corrections / updates found: none affecting 5-year OS; the 5-year landmark rates are the ones the
  trial reports. Later follow-up updates exist (6.5-year and 7.5-year data, e.g. published analyses
  using 7.5-year CheckMate 067 data, Eur J Cancer 2024, doi:10.1016/j.ejca.2024.115099) and the 5-year
  percentages remain 52%/44%/26%; the combination's median OS remains not reached.
- alternative explanation: the comparison "52% vs 26%" invites the reader to attribute the whole
  difference to adding ipilimumab to nivolumab, when 44% of the benefit is achievable with nivolumab
  alone — the incremental 8 percentage points from adding ipilimumab come at the cost of substantially
  more grade 3–4 immune-related toxicity. CheckMate 067 was sponsored by Bristol-Myers Squibb and is a selected,
  good-performance-status trial population.
- suggested corrected claim text: "In the three-arm CheckMate 067 trial (n=945, previously untreated
  advanced melanoma), 5-year overall survival was 52% with first-line nivolumab plus ipilimumab, 44%
  with nivolumab alone, and 26% with ipilimumab alone (HR for death 0.52 for the combination vs
  ipilimumab; Larkin et al., NEJM 2019)."

### V24 — ADAURA
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: N Engl J Med 2020;383(18):1711-1723, doi:10.1056/NEJMoa2027071,
  PMID 32955177 (Wu YL et al., DFS) and N Engl J Med 2023;389(2):137-147, doi:10.1056/NEJMoa2304594,
  PMID 37272535 (Tsuboi M et al., OS) — PubMed abstracts, accessed 2026-12-31
- what the record says: 2020: "In the overall population, 89% … and 52% … were alive and
  disease-free at 24 months (overall hazard ratio for disease recurrence or death, 0.20)"; primary
  endpoint was stage II–IIIA, where "90% … and 44% … alive and disease-free at 24 months (HR 0.17)".
  2023: "Among patients with stage II to IIIA disease, the 5-year overall survival was 85% in the
  osimertinib group and 73% in the placebo group (HR 0.49)"; "overall population … 88% … and 78%
  … (HR 0.49)". 682 randomised; osimertinib 80 mg daily for 3 years; "Funded by AstraZeneca".
- what is wrong or overstated in the claim: nothing numerically — every percentage and both HRs
  match. The one scope issue: 52%→89% (HR 0.20) is the **overall stage IB–IIIA secondary analysis**,
  not the trial's primary endpoint, which was stage II–IIIA DFS (44%→90%, HR 0.17). Mixing the two
  is defensible (the claim labels it "stage IB–IIIA") but it means the headline DFS contrast is the
  larger, less-advanced population. Both OS HRs are reported as 0.49, which is correct but looks
  like a typo. The claim also omits industry sponsorship and that the trial is not powered to show
  an OS difference in stage IB alone.
- corrections / updates found: no correction or retraction. Correspondence on the OS paper exists
  (NEJM 2023;389(14):1341-1342, doi:10.1056/NEJMc2309385) without changing the numbers. The OS
  analysis post-dates the DFS readout and its control arm's 5-year OS (73–78%) reflects substantial
  post-recurrence therapy, including osimertinib after unblinding.
- alternative explanation: the DFS gain is large and early (HR 0.17–0.20) but the OS gain is much
  smaller in relative terms (HR 0.49; 73%→85% = 12 points), which is what you expect when the
  placebo arm is rescued with osimertinib at recurrence — the OS benefit understates the true
  treatment effect, while the DFS benefit may overstate it because DFS on a 3-year TKI vs placebo
  counts an event at any recurrence even when salvage therapy cures. Cost (3 years of osimertinib)
  and the ~10–20% of patients with recurrence despite therapy are outside the claim. The trial is
  industry-funded and enrolled a highly selected (Eastern-Asian-enriched) population.
- suggested corrected claim text: "In ADAURA (n=682, resected stage IB–IIIA EGFR-mutated NSCLC),
  adjuvant osimertinib for 3 years improved 24-month disease-free survival from 52% to 89% overall
  (HR 0.20; primary endpoint stage II–IIIA: 44% to 90%, HR 0.17) and 5-year overall survival from
  78% to 88% overall (HR 0.49; stage II–IIIA 73% to 85%); funded by AstraZeneca."

### V25 — RTOG 0825
- verdict: VERIFIED
- confidence: HIGH
- primary record checked: N Engl J Med 2014;370(8):699-708, doi:10.1056/NEJMoa1308573,
  PMID 24552317 — Gilbert MR et al., "A randomized trial of bevacizumab for newly diagnosed
  glioblastoma" (Europe PMC abstract, accessed 2026-12-31)
- what the record says: "A total of 978 patients were registered, and 637 underwent randomization.
  There was no significant difference in the duration of overall survival … (median, 15.7 and 16.1
  months, respectively; hazard ratio for death in the bevacizumab group, 1.13). Progression-free
  survival was longer in the bevacizumab group (10.7 months vs. 7.3 months; hazard ratio for
  progression or death, 0.79)." "Over time, an increased symptom burden, a worse quality of life,
  and a decline in neurocognitive function were more frequent in the bevacizumab group."
  Conclusion: "Progression-free survival was prolonged but did not reach the prespecified
  improvement target." (Funded by the National Cancer Institute; NCT00884741.)
- what is wrong or overstated in the claim: nothing. "Below the prespecified target" is the
  authors' own phrasing; the target was a 30% reduction in the risk of progression or death. The
  claim correctly does not call the PFS difference a benefit.
- corrections / updates found: none; no retraction or correction. RTOG 0825 was one of two parallel
  trials published back-to-back in the same NEJM issue.
- alternative explanation: AVAglio (NEJM 2014;370:709-722, doi:10.1056/NEJMoa1308345, PMID
  24552318) found a statistically significant PFS prolongation with bevacizumab (10.6 vs 6.2 months, HR 0.64) whereas
  RTOG 0825's HR was 0.79, and neither trial improved overall survival — the contrast is largely a matter of
  endpoint definition and assessment schedule (AVAglio used investigator-assessed PFS and permitted
  a wider imaging window), plus the "pseudoresponse" artifact of anti-VEGF imaging change, which
  inflates apparent PFS; notably AVAglio also reported no OS benefit (HR 0.88, p=0.10) and more
  grade ≥3 adverse events (66.8% vs 51.3%). So AVAglio does not rescue the drug; it shows the PFS
  endpoint in glioblastoma is soft. Anyone citing the PFS number alone is citing the arm of the
  evidence that did not replicate.
- suggested corrected claim text: "In RTOG 0825 (n=637 randomised), adding bevacizumab to
  radiotherapy plus temozolomide in newly diagnosed glioblastoma prolonged progression-free survival
  (10.7 vs 7.3 months, HR 0.79) but missed the prespecified improvement target, did not improve
  overall survival (15.7 vs 16.1 months, HR 1.13), and worsened patient-reported quality of life and
  neurocognitive function; the parallel AVAglio trial reported a larger PFS effect with no OS gain."
