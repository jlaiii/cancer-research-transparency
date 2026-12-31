# Lane B2 — Selective reporting, endpoint switching and surrogate endpoints in cancer trials

**Scope.** This lane asks a narrower question than "are results posted at all" (Lane B1). It asks:
when a cancer trial's protocol and its published paper can both be read, do the outcomes match?
How often is a primary endpoint changed after the trial starts? And how much of FDA oncology
approval rests on surrogate endpoints rather than survival?

**Bottom line.** Selective outcome reporting in oncology is documented, measured and modest in
headline rate: 12-19% of trials in the four largest audits. The larger measured problem in the same
cohorts is not the switched primary endpoint but the undisclosed and unplanned one — 70% of
primary-endpoint changes went unmentioned in the paper in the largest study [S5], and 38% of trials
reported endpoints that had never been planned [S3]. Separately, most recent solid-tumour approvals
have no explicit overall-survival evidence [S7], and one such accelerated approval (bevacizumab in
breast cancer) was formally withdrawn in 2011 after its confirmatory trials [S11, S12, S13].

## 1. The anchor study, and what it is not

The reference point for outcome reporting bias is Chan, Hróbjartsson, Haahr, Gøtzsche and Altman,
JAMA 2004 [S1]. They matched 102 randomised trials approved by two Danish ethics committees in
1994-1995 to their publications, covering 3,736 outcomes. **62% of trials had at least one primary
outcome that was changed, introduced or omitted**; 50% of efficacy outcomes and 65% of harm
outcomes per trial were incompletely reported; significant outcomes were more likely to be fully
reported (efficacy OR 2.4, 95% CI 1.4-4.0). And 86% (42/49) of the trialists surveyed denied any
unreported outcome "despite clear evidence to the contrary".

That study is general medicine and predates trial registration. It establishes that the phenomenon
is real and measurable; it is not an oncology estimate. If this lane is cited, the oncology numbers
must be the ones below.

## 2. Oncology registry-versus-publication studies: the measured shares

Four audits with different designs converge on a similar order of magnitude.

**Perlmutter, Tran, Dechartres and Ravaud, Annals of Oncology 2017 [S2]** is the closest match to
the question actually asked, because it compared three sources: protocol, ClinicalTrials.gov and the
paper. Across 65 phase III oncology trials published in JCO or NEJM in 2014-2015 (81 primary
outcomes), **12% of trials showed a protocol-to-publication discrepancy, but 18.5% showed a
registry-to-publication discrepancy**. Registry entries were also poor quality: only 22% of registry
primary outcomes described all required items, against 73% for protocols and 75% for papers. Using
the registry alone detected discrepancies with 75% sensitivity and 89.5% specificity. This is the
most important methodological finding in the lane: the registry is a decent proxy for the protocol,
not a substitute for it.

**Raghav and colleagues, JCO 2015 [S3]** compared 74 oncology trials published in 2012 in JCO, NEJM
and the Lancet with their appended protocols. Nine trials (**12.2%**) had a primary-endpoint
discrepancy. But only 373 of 579 planned non-primary endpoints were reported (64.4%), 28 trials
(**37.8%**) reported a total of 65 unplanned endpoints of which 52 were not flagged as unplanned,
and 41.9% reported unplanned analyses of primary endpoints. Positive unplanned endpoints were
reported far more often than negative ones (OR 6.8).

**Florez and colleagues, JAMA Network Open 2023 [S5]** is the largest and most recent: all 755
complete phase 3 oncology RCTs on ClinicalTrials.gov through February 2020, using three detection
methods (registry tracked-change history, the article, protocol documents). **145 trials (19.2%) had
a primary-endpoint change; in 102 of them (70.3%) the change was not disclosed in the manuscript.**
Detection rates varied sharply by method (31.8% where multiple protocol versions exist, 16.1% where
none), and primary-endpoint changes were associated with trial positivity (adjusted OR 1.86, 95% CI
1.25-2.82) — a signal that switching is not benign, though it is an association, not proof of cause.

**Pellat, Boutron and Ravaud, BMC Cancer 2022 [S6]** looked at one tumour type: 101
colorectal-cancer RCTs published 2018-2021. **23% had primary-outcome switching** and 49% had been
registered only retrospectively. Where direction was assessable (16 trials), 6 (38%) shifted toward
statistically significant results.

Read together: the headline rate of primary-outcome discrepancy in oncology sits between 12% and
19% (23% in the colorectal subset), with the registry-based figure slightly higher than the
protocol-based figure because registry entries are less precise. These are measured, not anecdotal.

## 3. Named examples of a primary outcome changed after study start

The instruction for this lane was to read the ClinicalTrials.gov "History of Changes" tab for two
trials. That route was blocked: the internal history endpoint returns HTTP 403 to automated fetches
(`/api/int/studies/NCT06425991/history`), the study record pages are JavaScript-rendered behind a
browser check, and a headless-browser attempt ended at the "Checking your browser" interstitial
[S17]. What the registry API does return is the *current* record only, with no version history.

Two examples were therefore documented from published, peer-reviewed disclosures, and labelled as
such. Each is a genuine post-commencement primary-endpoint change in a cancer trial, and for the
first the registry record independently corroborates the amended endpoint.

- **NCT01627197** (stage III bladder cancer after cystectomy; iScience 2026 [S14]): "The protocol
  was amended after the trial had commenced: the primary outcome was changed from CSS to RFS in the
  first amendment, and the target sample size was reduced from 212 to 184 in June 2021, when accrual
  had reached 186 patients." The registry record for NCT01627197, first posted 25 June 2012, now
  lists a single primary outcome, "recurrence free survival rate" [S16]. The original registered
  endpoint cannot be read from the API, which is exactly the gap that blocked verification.
- **Metastatic breast cancer ePRO trial**, JAMA Oncology 2026 [S15]: "After an early protocol
  amendment on July 19, 2021, when 25 patients had been enrolled (13 control; 12 intervention), the
  primary outcome was changed from 12-month to 6-month fatigue because substantial 12-month
  attrition was anticipated." No NCT number appears in the article text, so registration was
  probably in a non-US registry and could not be cross-checked.

Note what these two cases show: the change in each was disclosed and explained (attrition, accrual
timing), so they illustrate the mechanism rather than misconduct. The undisclosed, silent switch is
the phenomenon quantified in [S5].

## 4. How much FDA oncology approval rests on surrogates?

The cleanest recent number comes from a single-author appraisal, so weight it accordingly. **Cherny,
Nature Reviews Clinical Oncology 2022 [S7]** counted every FDA approval of a therapeutic agent for
adult solid tumours in 2017-2021 — 161 approvals — and found that **less than a third (27%) were
supported by unequivocal evidence of an overall-survival benefit**; most were supported by positive
surrogate-endpoint signals. Roughly 20% of new indications scored low and 44% intermediate on the
ESMO Magnitude of Clinical Benefit Scale.

Three corroborating data points, each measured in its own sample: Chen, Raghunathan and Prasad
(2019) [S8] examined 85 indications for 59 cancer drugs approved on the surrogate of response rate
(2006-2018); 53 (62%) were granted accelerated approval; the median response rate was 41% and 47% of
indications had a response rate below 40%. Liu, Kesselheim and Cliff (2024) [S9] found that of 48
accelerated-approval indications later converted to regular approval, 19 (40%) were converted on
overall survival and 21 (44%) on progression-free survival. So the "about three-quarters of
approvals lack OS evidence" figure is consistent with the conversion data, while the exact 73% is
specific to Cherny's 161-approval sample and his definition of "unequivocal".

## 5. The bevacizumab breast-cancer withdrawal, 2011

This is the best-documented regulatory decision driven by the surrogate problem, and the primary
record is retrievable.

- **Approval:** 22 February 2008, accelerated approval of bevacizumab with paclitaxel for first-line
  HER2-negative metastatic breast cancer, based on study E2100. E2100 showed a PFS hazard ratio of
  0.48 (95% CI 0.39-0.61) and an estimated **5.5-month median PFS difference**, with no significant
  OS difference (OS HR 0.87, 95% CI 0.72-1.05). FDA's Office of New Drugs recorded that ODAC voted
  5-4 against approval in December 2007 [S12].
- **Confirmatory trials:** AVADO and RIBBON1. Both showed statistically significant PFS gains but
  far smaller: AVADO HR 0.62 with a **0.9-month** median difference; RIBBON1 HR 0.64 with **1.2
  months** (taxane/anthracycline) and HR 0.69 with 2.9 months (capecitabine). The collateral trial
  AVF2119g had already failed on PFS and OS. The OND memo states plainly: "These two trials failed
  to confirm the magnitude of benefit originally observed in the E2100 study on which accelerated
  approval was based. In addition, there was an overall increase in serious adverse events related
  to bevacizumab" [S12].
- **Decision date:** the Commissioner's final decision was issued **18 November 2011**; the
  withdrawal took effect that day and was confirmed in the Federal Register on 27 February 2012 (77
  FR 11554, Docket FDA-2010-N-0621) [S13].
- **Exact FDA reasoning**, Commissioner Margaret Hamburg, 18 November 2011: "After reviewing the
  available studies it is clear that women who take Avastin for metastatic breast cancer risk
  potentially life-threatening side effects without proof that the use of Avastin will provide a
  benefit, in terms of delay in tumor growth, that would justify those risks. Nor is there evidence
  that use of Avastin will either help them live longer or improve their quality of life." She also
  said: "This was a difficult decision" [S11].

Precision matters here: the drug was not shown to be without effect on the surrogate; both
confirmatory trials had statistically significant PFS results. The withdrawal rested on the *size*
of the surrogate gain (0.9-1.2 months rather than 5.5) combined with no OS or quality-of-life
benefit and added serious adverse events. It is a regulator's judgement about the adequacy of a
surrogate, not a finding of misconduct, and the 2007 advisory committee split 5-4 shows the original
approval was contested from the start. (Note on sourcing: the original fda.gov URLs for the press
release and the 69-page decision now return 404; the press release was read from the Internet
Archive capture of 20 November 2011, and the decision's substance from FDA's own OND memorandum
still hosted on fda.gov, plus the Federal Register notice.)

## 6. Accelerated approvals: withdrawals and late confirmatory trials

**Liu, Kesselheim and Cliff, JAMA 2024 [S9]** followed 129 cancer drug-indication pairs granted
accelerated approval from 2013 to 2023. Of the 46 with more than five years of follow-up (approved
2013-2017): 29 (63%) converted to regular approval, **10 (22%) were withdrawn**, and 7 (15%) were
still unresolved after a median 6.3 years. Fewer than half (20/46, 43%) demonstrated OS or
quality-of-life benefit in confirmatory trials. Median time to withdrawal fell from 9.9 to 3.6
years; median time to conversion rose from 1.6 to 3.6 years.

**Tibau and colleagues, JAMA Network Open 2025 [S10]** studied 102 accelerated-approval indications
that had converted to regular approval between 1992 and 2022: median time to conversion was 3.1
years (IQR 1.9-4.8), and **21% of confirmatory trials were initiated only after accelerated
approval**. That is the measurable core of "delayed confirmatory trials": not usually refusal to
study, but late initiation and long conversion times.

## 7. Is endpoint switching independent of sponsorship, or larger for industry?

The one study that measured this directly in oncology found the opposite of the common assumption.
**Falk Delgado and Falk Delgado, Scientific Reports 2017 [S4]** examined 216 pharmaceutical
oncology RCTs reporting on a surrogate primary outcome, published in 2015. Outcome switching was
present in **18% (39/216)**. For-profit funding was associated with **lower** odds of switching:
unadjusted OR 0.27 (95% CI 0.11-0.62, p=0.002), adjusted OR 0.22 (95% CI 0.07-0.74, p=0.01). Any
author conflict of interest was not associated (adjusted OR 1.22, 95% CI 0.41-3.65). Switching was
24% (19/78) among retrospectively registered protocols versus 14% (20/138) among prospectively
registered ones (p=0.06), and male first authorship was associated (adjusted OR 3.05).

So on the available measurement the claim "industry switches endpoints more" is **disproven for this
sample** — and the 11/39 versus 101/177 funding split (28% vs 57%) is a large difference in the
opposite direction. Caveats are real: one cross-section, one year, restricted to surrogate-primary
trials, self-classified funding, and it compares published articles rather than registry edits.
Industry's documented problems are better evidenced elsewhere (surrogate-based approval, price,
trial design), not in the switching rate.

## 8. What this lane cannot say

Nothing here supports a claim of deliberate suppression or fraud: the category for every finding in
this lane is poor methodology or a structural feature of the regulatory system. The measured
phenomenon is real but bounded, and the biggest documented driver of a misleading evidence base in
oncology is not the switched endpoint but (a) endpoints that were never planned and never flagged,
(b) surrogate endpoints substituting for survival, and (c) slow or absent confirmatory evidence
after accelerated approval. The two registry-history examples requested could not be read from the
registry itself (see notes).
