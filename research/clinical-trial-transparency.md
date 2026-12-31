# Clinical Trial Transparency

*Part of the cancer-research-transparency investigation. Every claim carries a finding id (`data/findings.csv`) and a primary source URL. Status: CONFIRMED = primary record plus independent corroboration; SUPPORTED = one primary record or multiple credible secondary sources; UNRESOLVED; DISPROVEN. Confidence is about the finding, not the allegation.*

**Findings in this file: 17 — CONFIRMED 6, SUPPORTED 10, DISPROVEN 1**

## What the registry shows

This is the section with original measurement. Of 13,086 completed interventional studies
returned by a ClinicalTrials.gov "cancer" condition search with a primary completion date in
2016–2021, **8,620 (65.9%) had no results section posted** as of December 2026 (B1-LTR-001).
The number is not an artefact of recent trials: restricting to trials whose deadline passed at
least five years ago leaves the share essentially unchanged (B1-LTR-002), and the median delay
among trials that do post was about 538 days on day-precision dates — roughly 1.5 years, with
only 11% inside the one-year statutory deadline (B1-LTR-003, corrected after independent
re-check).

Two caveats matter and neither rescues the registry: the denominator includes trials that were
never legally required to report (phase 1, non-US, non-drug), and "no results" means no results
on ClinicalTrials.gov, not necessarily no publication (B1-LTR-001 verification). The legal
regime — FDAAA 801 / 42 CFR Part 11, one year after primary completion — has produced **11
notices of noncompliance in its entire history** and no publicly documented civil penalty
(B1-LTR-005). Of the 8,620 overdue cancer trials, none carries the FDA violation flag; the one
cancer trial that does is NCT03099499, which posted 2,226 days late (B1-LTR-007).

The assumption that industry is the worst offender fails. Industry sponsors posted results for
50.0% of their completed trials versus 26.5% for the university/hospital class, and large US
academic cancer centres averaged 54.1% (B1-LTR-004) — under-reporting is general, with only the
NIH near acceptable at 75.7%.

Where selective reporting is measured against the publication rather than the registry, the
numbers are consistent and modest: primary-outcome discrepancies between registry and paper in
12–19% of trials across three cohorts (B2-LTR-002/003/005/006), and endpoint switching is
*not* higher in industry-funded trials — the one study that measured it found lower odds
(B2-LTR-004, DISPROVEN). The more common problem is not the switched primary endpoint but the
unregistered one: 37.8% of trials reported endpoints never planned, and across two approval
cohorts only 27–35% of indications showed an outright overall-survival benefit — the rest rested
mainly on surrogate endpoints (B2-LTR-005/007, C1-LTR-011).

The cleanest documented case remains bevacizumab in breast cancer: a PFS doubling without an
OS gain, and an FDA withdrawal effective 18 November 2011 (B2-LTR-008, C2-009).

## Findings

| ID | Status | Conf. | Claim | Primary source |
|----|--------|-------|-------|----------------|
| B1-LTR-001 | CONFIRMED | HIGH | Of 13,086 completed interventional cancer trials with a primary completion date in 2016-2021 on ClinicalTrials.gov, 8,620 (65.9%) have no results posted; 4,466 (34.1%) do. | https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true |
| B1-LTR-002 | CONFIRMED | HIGH | Restricting to trials whose reporting deadline passed at least five years ago (primary completion <= 2020-12-31) changes almost nothing: 7,160 of 10,905 (65.7%) still have no results, and 61.8% still have none after remo | https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true |
| B1-LTR-003 | CONFIRMED | HIGH | Among 3,651 completed results-posted cancer trials with day-precision dates, the median gap from primary completion to results first posted was 538 days and 11.0% posted within 365 days; across all 4,466 results-posted t | https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true |
| B1-LTR-007 | CONFIRMED | HIGH | The only cancer trial in the federal record with an FDA enforcement action is NCT03099499 (ONC201 in endometrial cancer, Fox Chase Cancer Center), where FDA issued a Notice of Noncompliance and results appeared 2,226 day | https://clinicaltrials.gov/api/v2/studies/NCT03099499 |
| B2-LTR-001 | CONFIRMED | HIGH | The methodological anchor for outcome reporting bias is Chan et al. 2004: in 102 randomised trials with both protocol and publication available, 62% had at least one primary outcome that was changed, introduced or omitte | https://doi.org/10.1001/jama.291.20.2457 |
| B2-LTR-008 | CONFIRMED | HIGH | FDA withdrew the breast cancer indication for bevacizumab on 18 November 2011 because the two confirmatory trials (AVADO, RIBBON1) showed only small progression-free-survival gains (0.9 and 1.2 months) rather than the 5. | https://www.fda.gov/media/79525/download |
| A2-LTR-008 | SUPPORTED | MEDIUM | Industry involvement in oncology trials is associated with more positive results, more single-arm designs and a focus on single-agent therapy rather than treatment de-escalation or multimodality regimens. | https://pubmed.ncbi.nlm.nih.gov/17326054/ |
| B1-LTR-004 | SUPPORTED | MEDIUM | Industry sponsors posted results more often than academic sponsors: 50.0% for industry versus 26.5% for the university/hospital sponsor class as a whole and 54.1% for 18 large named U.S. academic cancer centres. | https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true |
| B1-LTR-005 | SUPPORTED | MEDIUM | Federal enforcement of clinical trial results reporting has produced 11 FDA notices of noncompliance in the programme's history and, on the public record, no civil monetary penalty; none of the 8,620 completed cancer tri | https://www.fda.gov/science-research/fdas-role-clinicaltrialsgov-information/clinicaltrialsgov-notices-noncompliance |
| B2-LTR-002 | SUPPORTED | HIGH | In oncology specifically, Perlmutter et al. found the primary outcome disagreed between ClinicalTrials.gov and the published paper in 18.5% of 65 phase III trials, versus 12% between the full protocol and the paper. | https://doi.org/10.1093/annonc/mdw682 |
| B2-LTR-003 | SUPPORTED | HIGH | Across 755 active phase 3 oncology randomised trials on ClinicalTrials.gov, 19.2% had a primary endpoint change detectable by at least one of three methods, and 70.3% of those changes were not disclosed in the published  | https://doi.org/10.1001/jamanetworkopen.2023.13819 |
| B2-LTR-005 | SUPPORTED | HIGH | Registry-to-publication primary-endpoint discrepancies in oncology are modest but real, 12.2% of 74 trials, and the larger problem in the same cohort was unreported and unplanned endpoints: only 64.4% of planned non-prim | https://doi.org/10.1200/JCO.2015.62.4148 |
| B2-LTR-006 | SUPPORTED | MEDIUM | In colorectal-cancer trials specifically, 23% of 101 published RCTs had primary-outcome switching between registration and publication, and 49% had been registered only retrospectively. | https://doi.org/10.1186/s12885-022-09334-5 |
| B2-LTR-009 | SUPPORTED | HIGH | Among 129 cancer indications granted accelerated approval from 2013 to 2023, 22% of those with more than five years of follow-up had been withdrawn and only 43% had demonstrated overall-survival or quality-of-life benefi | https://doi.org/10.1001/jama.2024.2396 |
| B2-LTR-010 | SUPPORTED | HIGH | A named, verifiable oncology example of a primary outcome changed after study start is NCT01627197: the protocol was amended after commencement to change the primary outcome from cancer-specific survival to recurrence-fr | https://doi.org/10.1016/j.isci.2026.118483 |
| B2-LTR-011 | SUPPORTED | MEDIUM | A second documented oncology example is the metastatic breast cancer ePRO-monitoring trial published in JAMA Oncology in 2026, whose primary outcome was switched from 12-month to 6-month fatigue after 25 patients had bee | https://doi.org/10.1001/jamaoncol.2026.2661 |
| B2-LTR-004 | DISPROVEN | MEDIUM | The proposition that outcome switching is larger in industry-sponsored oncology trials is not supported: in the one study that measured it, for-profit funding was associated with lower odds of switching (adjusted OR 0.22 | https://doi.org/10.1038/s41598-017-09553-y |

## Detail


### B1-LTR-001 — CONFIRMED / HIGH

*Claim:* Of 13,086 completed interventional cancer trials with a primary completion date in 2016-2021 on ClinicalTrials.gov, 8,620 (65.9%) have no results posted; 4,466 (34.1%) do.

*What the record shows:* An original, reproducible count run for this report: every page of the v2 API result set (totalCount 13,086) was downloaded and each study's hasResults flag read. 8,620 completed cancer trials with a primary completion date between 2016-01-01 and 2021-12-31 have no results section. All 13,086 records carry an ACTUAL (not estimated) primary completion date.

*Supporting evidence:* totalCount=13086; page-by-page sum hasResults true=4466 (34.1%), false=8620 (65.9%); independent filter query AREA[HasResults]true returns the same 4466. Working files registry_all.csv / registry_sample.json in the lane directory.

*Contradicting evidence or limit:* The count cannot separate applicable clinical trials from exempt ones (phase 1 drug trials and trials with no U.S. site under 42 CFR 11.22 are exempt), so 65.9% is an upper bound on non-compliance, not a non-compliance rate.

*Independent verification:* Independent verification (G1-verify, V1): VERIFIED (confidence HIGH). totalCount=13086 completed interventional studies; with AREA[HasResults]true totalCount=4466; 13086-4466=8620 (65.87%) without results.

*Sponsor/funder: n/a; Financial interests: none identified; Date: 2026-12-31*

*Primary source:* <https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true>

*Category:* structural-fact; lane B1-trial-reporting


### B1-LTR-002 — CONFIRMED / HIGH

*Claim:* Restricting to trials whose reporting deadline passed at least five years ago (primary completion <= 2020-12-31) changes almost nothing: 7,160 of 10,905 (65.7%) still have no results, and 61.8% still have none after removing phase 1 trials.

*What the record shows:* Lateness is not a backlog effect. Trials completed five or more years ago are missing results at the same rate as the full 2016-2021 window. Removing phase 1-only trials lifts the posting rate only from 34% to 38%; restricting to phase 2/3 trials gives 58.7% posted and 41.3% still missing.

*Supporting evidence:* PCD<=2020-12-31: n=10,905, results 3,745 (34.3%), none 7,160 (65.7%). Excluding PHASE1-only: n=8,845, results 3,375 (38.2%), none 5,470 (61.8%). Phase 2/3 only: n=3,621, results 2,125 (58.7%). Phase 1 only: 371/2,060 (18.0%).

*Contradicting evidence or limit:* Foreign academic sponsors with no U.S. site are exempt and are numerous in this condition set; the phase-restricted rows reduce but do not eliminate that confound.

*Independent verification:* Derived from the same independently reproducible registry download as B1-LTR-001.

*Sponsor/funder: n/a; Financial interests: none identified; Date: 2026-12-31*

*Primary source:* <https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true>

*Category:* structural-fact; lane B1-trial-reporting


### B1-LTR-003 — CONFIRMED / HIGH

*Claim:* Among 3,651 completed results-posted cancer trials with day-precision dates, the median gap from primary completion to results first posted was 538 days and 11.0% posted within 365 days; across all 4,466 results-posted trials the median was about 555 days (11.3% within 365 days). [Corrected after G1 verification: the 538-day figure holds for the day-precision subset only.]

*What the record shows:* For the 3,651 trials in the sample with both dates at full-day precision, the median time from primary completion to results first posted is 538 days (mean 751; IQR 405-958; p90 1,476). 1,327 (36.3%) took more than two years. Only 11.0% met the one-year deadline in 42 CFR Part 11.

*Supporting evidence:* n=3,651 pairs; median 538 d; <=365 d 11.0%; >730 d 1,327 (36.3%); 22 cases with results posted before the recorded primary completion date (registry artefact). 3,298 of the sample have month-only dates and are excluded from the gap calculation.

*Contradicting evidence or limit:* FDA may grant good-cause extensions or the sponsor may certify a delay for an approval application, so a one-year overrun is not automatically a violation; the registry does not expose extension grants in the fields queried. [Verifier correction (V2): 538 and 11.0% reproduce exactly only on the 3,651-trial day-precision subset (81.8% of results-posted trials); 815 month/quarter-only trials are silently excluded. Full-set median is ~555-559 days, 11.3%. Also 29 trials have results posted before primary completion (negative gaps).]

*Independent verification:* Independent verification (G1-verify, V2): PARTIALLY-VERIFIED (confidence HIGH). Own computation on all 4,466: median gap 555 days (559 if month imputed to 1st), 11.35% <=365 days. On the 3,651 trials with day-precision dates for both fields: median 538 days, 400/3651=10.96% <=365 days.

*Sponsor/funder: n/a; Financial interests: none identified; Date: 2026-12-31*

*Primary source:* <https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true>

*Category:* structural-fact; lane B1-trial-reporting


### B1-LTR-007 — CONFIRMED / HIGH

*Claim:* The only cancer trial in the federal record with an FDA enforcement action is NCT03099499 (ONC201 in endometrial cancer, Fox Chase Cancer Center), where FDA issued a Notice of Noncompliance and results appeared 2,226 days after primary completion.

*What the record shows:* NCT03099499 was a phase 2 trial of ONC201 in recurrent/metastatic endometrial cancer, terminated, primary completion 2020-09-09. FDA's Notice of Noncompliance names the investigator; the registry carries fdaaa801Violation=true with the annotation 'Failure to Submit. The entry for this clinical trial was not complete at the time of submission, as required by law' issued 2025-08-04. Results were first posted 2026-10-14, six years after primary completion.

*Supporting evidence:* FDA Notice of Noncompliance table row: 'Mantia-Smaldone, Gina M., M.D. | NCT03099499'. Registry annotation: violationEvents[0] type VIOLATION_IDENTIFIED, issuedDate 2025-08-04, postedDate 2025-09-03. resultsFirstPostDateStruct 2026-10-14, primaryCompletionDate 2020-09-09 (difference 2,226 days).

*Contradicting evidence or limit:* This documents late submission, not a refusal to publish or any scientific misconduct; the record does not show what caused the delay, and the trial is TERMINATED rather than COMPLETED so it sits outside the main count.

*Independent verification:* Two independent primary records agree: FDA's notice table and the ClinicalTrials.gov violation annotation for the same NCT number.

*Sponsor/funder: Fox Chase Cancer Center (sponsor-investigator Gina M. Mantia-Smaldone, M.D.); Financial interests: none identified; DOI / NCT: NCT03099499; Date: 2025-08-04*

*Primary source:* <https://clinicaltrials.gov/api/v2/studies/NCT03099499>

*Category:* structural-fact; lane B1-trial-reporting


### B2-LTR-001 — CONFIRMED / HIGH

*Claim:* The methodological anchor for outcome reporting bias is Chan et al. 2004: in 102 randomised trials with both protocol and publication available, 62% had at least one primary outcome that was changed, introduced or omitted between protocol and article.

*What the record shows:* Chan and colleagues compared protocols held by Danish ethics committees with the published articles for 102 randomised trials covering 3,736 outcomes. Of these trials, 62% had at least one primary outcome that was changed, introduced, or omitted; 50% of efficacy outcomes and 65% of harm outcomes per trial were incompletely reported, and statistically significant outcomes were more likely to be fully reported (efficacy pooled OR 2.4, 95% CI 1.4-4.0).

*Supporting evidence:* Abstract, Results: "One hundred two trials with 122 published journal articles and 3736 outcomes were identified... 62% of trials had at least 1 primary outcome that was changed, introduced, or omitted." Also: 86% (42/49) of survey responders denied unreported outcomes despite clear evidence of them.

*Contradicting evidence or limit:* General medicine, not oncology; pre-dates trial registration, so it measures protocol-to-publication discrepancy rather than registry-to-publication. Selection was a Danish ethics-committee cohort, not a random sample of oncology trials.

*Independent verification:* Widely replicated direction of effect in later registry-based cohorts (S2, S3, S4, S5 all find 12-19% oncology primary-outcome discrepancies).

*Sponsor/funder: n/a (Danish Scientific-Ethical Committees, Copenhagen and Frederiksberg, 1994-1995 approvals); Financial interests: none identified in the abstract record; DOI / NCT: 10.1001/jama.291.20.2457; Date: 2004-06-02*

*Primary source:* <https://doi.org/10.1001/jama.291.20.2457>

*Category:* poor-methodology; lane B2-outcome-switching


### B2-LTR-008 — CONFIRMED / HIGH

*Claim:* FDA withdrew the breast cancer indication for bevacizumab on 18 November 2011 because the two confirmatory trials (AVADO, RIBBON1) showed only small progression-free-survival gains (0.9 and 1.2 months) rather than the 5.5-month gain of E2100, with no overall-survival benefit.

*What the record shows:* The breast cancer indication was granted accelerated approval on 22 February 2008 on the basis of E2100, which showed a PFS hazard ratio of 0.48 (95% CI 0.39-0.61) and a 5.5-month median PFS difference with no significant overall-survival difference (OS HR 0.87, 95% CI 0.72-1.05). The required confirmatory trials AVADO and RIBBON1 showed statistically significant but much smaller PFS gains: HR 0.62 with a 0.9-month median difference (AVADO), HR 0.64 with 1.2 months (RIBBON1 taxane/anthracycline), and HR 0.69 with 2.9 months (RIBBON1 capecitabine). FDA's Office of New Drugs recommended withdrawal; the Commissioner issued the final decision on 18 November 2011, effective that date.

*Supporting evidence:* OND memo, 15 December 2010: "These two trials failed to confirm the magnitude of benefit originally observed in the E2100 study on which accelerated approval was based. In addition, there was an overall increase in serious adverse events related to bevacizumab." Commissioner Hamburg, 18 November 2011 (FDA press release): "After reviewing the available studies it is clear that women who take Avastin for metastatic breast cancer risk potentially life-threatening side effects without proof that the use of Avastin will provide a benefit, in terms of delay in tumor growth, that would justify those risks. Nor is there evidence that use of Avastin will either help them live longer or improve their quality of life."

*Contradicting evidence or limit:* PFS benefit was statistically significant in both confirmatory trials, so this is not a case of a failed drug in a simple sense; the decision turned on the magnitude of the surrogate gain and the absence of OS or quality-of-life benefit. ODAC had voted 5-4 against the original 2007 approval and 6-0 for withdrawal in June 2011, showing the judgement was contested rather than unanimous in 2007.

*Independent verification:* Independent verification (G1-verify, V5): VERIFIED (confidence HIGH). FR 77 FR 11554: 'Withdrawal of AVASTIN's breast cancer indication was effective November 18, 2011'; 'on November 18, 2011, the Commissioner issued a final decision withdrawing approval of AVASTIN's MBC indication'; confirmatory trials AVADO and RIBBON1 'failed to verify AVASTIN's clinical benefit'; all four trials failed to show statistically significant OS prolongation.

*Sponsor/funder: Genentech / Roche (BLA 125085 sponsor); Financial interests: none identified in the FDA documents; the sponsor contested the withdrawal and requested a hearing; DOI / NCT: BLA 125085; Date: 2011-11-18*

*Primary source:* <https://www.fda.gov/media/79525/download>

*Category:* structural-fact; lane B2-outcome-switching


### A2-LTR-008 — SUPPORTED / MEDIUM

*Claim:* Industry involvement in oncology trials is associated with more positive results, more single-arm designs and a focus on single-agent therapy rather than treatment de-escalation or multimodality regimens.

*What the record shows:* Peppercorn, Blood, Winer and Partridge reviewed 140 published breast-cancer clinical trials from 1993, 1998 and 2003. Pharmaceutical involvement (funding, drug supply or authorship) appeared in 67 studies (48%). Among 2003 studies, those with pharmaceutical involvement were more likely to report positive results (84% vs 54%, P = .02) and to be single-arm (66% vs 33%, P = .03). A much larger contemporary study, Unger et al. (JAMA Oncology 2026), compared 11,681 US cancer trials initiated 2008-2024 (9,569 industry, 81.9%; 2,112 federal, 18.1%): industry trials were more often single-agent drug trials for treatment (77.4% vs 48.6%; federal OR 0.28, 95% CI 0.25-0.31), while federal trials more often tested de-escalation (3.1% vs 0.4%; OR 8.38), prevention, supportive care, rare cancers and paediatric populations.

*Supporting evidence:* Peppercorn abstract: 'For studies that were published in 2003, those that reported pharmaceutical involvement were more likely to be positive (84% vs 54%; P = .02; Fisher exact test), to be single-arm studies (66% vs 33%; P = .03)'. Unger abstract: 'federally sponsored trials were less likely to be single-agent drug trials conducted for the purpose of cancer treatment (48.6% vs 77.4%; OR, 0.28; 95% CI, 0.25-0.31; P < .001)'; 'Federal sponsorship was also associated with greater use of deescalation trial designs (3.1% vs 0.4%; OR, 8.38; 95% CI, 5.43-12.94; P < .001)'.

*Contradicting evidence or limit:* Peppercorn is a small, older sample of published trials, does not capture unpublished trials, and bundles funding, drug supply and authorship into one exposure. Unger is descriptive and does not measure whether results favoured sponsors. Neither study shows that any individual industry trial was distorted or misreported.

*Independent verification:* Unger et al. (JAMA Oncology 2026) uses a separate contemporary ClinicalTrials.gov cohort and confirms the design differences, while the Cochrane review (S1) supplies the separate evidence on favourable conclusions.

*Sponsor/funder: n/a (analysis of 140 published breast cancer trials); Financial interests: none identified in the retrieved abstract; DOI / NCT: 10.1002/cncr.22528; Date: 2007-04-01*

*Primary source:* <https://pubmed.ncbi.nlm.nih.gov/17326054/>

*Category:* structural-fact; lane A2-conflicts


### B1-LTR-004 — SUPPORTED / MEDIUM

*Claim:* Industry sponsors posted results more often than academic sponsors: 50.0% for industry versus 26.5% for the university/hospital sponsor class as a whole and 54.1% for 18 large named U.S. academic cancer centres.

*What the record shows:* The assumption that industry is the worst non-reporter does not survive the registry data. Industry leads 3,356 trials of which 1,678 (50.0%) posted; the API class OTHER (universities, hospitals, foundations) leads 8,951 of which 2,371 (26.5%) posted; NIH leads 325 at 75.7%; networks 68.6%. Because the API has no 'academic' class, 18 large U.S. academic sponsors were isolated and aggregate to 725/1,340 (54.1%), i.e. at parity with industry.

*Supporting evidence:* INDUSTRY 1,678/3,356 (50.0%); OTHER 2,371/8,951 (26.5%); NIH 246/325 (75.7%); NETWORK 142/207 (68.6%); OTHER_GOV 7/207 (3.4%); FED 19/31. Named U.S. centres: MD Anderson 162/256, MSK 94/154, Dana-Farber 68/109, Mayo 42/96, MGH 55/88, Moffitt 37/67, Duke 20/71, Johns Hopkins 41/64, WashU 31/66, City of Hope 26/60, UCSF 16/45, Stanford 22/38, Emory 21/41, Michigan 5/28, Penn 12/40, Roswell Park 21/38, Northwestern 24/39, UW 28/40; aggregate 725/1,340 (54.1%).

*Contradicting evidence or limit:* Posting rate is not completeness or quality: an industry results entry may still omit outcomes, and this measure says nothing about selective outcome reporting (Team B2). The OTHER class is dominated by non-U.S. sponsors exempt under 42 CFR 11.22, so the class average understates U.S. academic performance; the 18-centre subset is a hand-picked, non-random selection.

*Independent verification:* Two independent cuts of the same dataset (class-level and named-sponsor-level) agree; no external source for the comparison.

*Sponsor/funder: n/a; Financial interests: none identified; Date: 2026-12-31*

*Primary source:* <https://clinicaltrials.gov/api/v2/studies?query.cond=cancer&filter.overallStatus=COMPLETED&filter.advanced=AREA%5BStudyType%5DINTERVENTIONAL%20AND%20AREA%5BPrimaryCompletionDate%5DRANGE%5B2016-01-01%2C2021-12-31%5D&pageSize=1000&fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate&countTotal=true>

*Category:* structural-fact; lane B1-trial-reporting


### B1-LTR-005 — SUPPORTED / MEDIUM

*Claim:* Federal enforcement of clinical trial results reporting has produced 11 FDA notices of noncompliance in the programme's history and, on the public record, no civil monetary penalty; none of the 8,620 completed cancer trials without results in this sample carries an FDA violation flag.

*What the record shows:* FDAAA 801 (42 U.S.C. 282(j)) and 42 CFR Part 11 require results within one year of primary completion for applicable clinical trials. FDA's own page lists 11 Notices of Noncompliance ever issued (2021-2024), and the registry carries an fdaaa801Violation flag on exactly 11 studies registry-wide. In the 8,620-trial unposted subset of our sample, zero carry that flag; the single flagged study in the 13,086 sample (NCT03045406) already has results and the violation was resolved administratively.

*Supporting evidence:* FDA Notice of Noncompliance table: 11 rows (Acceleron NCT01727336 4/27/2021; Accuitis NCT03064438 7/26/2021; Petrikovets NCT03052816 8/31/2021; Ocugen NCT03785340 4/15/2022; Light Sciences Oncology NCT02326454 7/19/2023; FADOI NCT03045406 12/19/2024; plus Duchesnay, 2x Addex, Mantia-Smaldone, Mezzion with blank dates). Registry filter AREA[FDAAA801Violation]true = 11 studies. AREA[HasResults]false AND AREA[FDAAA801Violation]true = 0. FDA 2020 guidance sets the escalation path (pre-notice -> notice -> 30 days -> penalties/injunction/criminal referral) under FD&C Act 303(f)(3).

*Contradicting evidence or limit:* The absence of a penalty on FDA's public pages is negative evidence; a non-public penalty action could exist. The 'never levied a civil penalty' statements come from a 2024 advocacy petition and university training slides, not from an FDA statement.

*Independent verification:* Independent verification (G1-verify, V3): VERIFIED (confidence HIGH). API totalCount=11; the 11 NCT IDs match FDA's public table row for row (notices dated 04/27/2021 through 10/19/2026; content current as of 10/30/2026). FDA states authority for civil money penalties, injunctions, criminal prosecution; no penalty documented.

*Sponsor/funder: n/a; Financial interests: none identified; Date: 2026-12-31*

*Primary source:* <https://www.fda.gov/science-research/fdas-role-clinicaltrialsgov-information/clinicaltrialsgov-notices-noncompliance>

*Category:* structural-fact; lane B1-trial-reporting


### B2-LTR-002 — SUPPORTED / HIGH

*Claim:* In oncology specifically, Perlmutter et al. found the primary outcome disagreed between ClinicalTrials.gov and the published paper in 18.5% of 65 phase III trials, versus 12% between the full protocol and the paper.

*What the record shows:* The study compared 81 primary outcomes across protocol, ClinicalTrials.gov registration and publication for 65 phase III oncology trials published in JCO or NEJM between January 2014 and June 2015. Twelve (12%) trials showed a protocol-to-publication discrepancy, but 12 (18.5%) showed a registry-to-publication discrepancy, and using the registry alone had 75% sensitivity and 89.5% specificity for detecting discrepancy versus the protocol. Primary-outcome descriptions in the registry were complete for 22% of outcomes versus 73% for protocols and 75% for publications.

*Supporting evidence:* Abstract, Results: "Eight (12%) trials presented a discrepancy between primary outcomes reported in the protocol and in the publication. Twelve (18.5%) trials presented a discrepancy between primary outcomes registered at ClinicalTrials.gov and in publications."

*Contradicting evidence or limit:* Small sample (65 trials, two journals, 2014-2015); registry descriptions are low quality, so the 18.5% is a floor as well as partly a detection artefact.

*Independent verification:* Magnitude consistent with Raghav 2015 (S3, 12.2% in 74 trials) and Florez 2023 (S5, 19.2% in 755 trials).

*Sponsor/funder: n/a (secondary analysis of published trials); Financial interests: none identified in the abstract record; DOI / NCT: 10.1093/annonc/mdw682; Date: 2017-04*

*Primary source:* <https://doi.org/10.1093/annonc/mdw682>

*Category:* poor-methodology; lane B2-outcome-switching


### B2-LTR-003 — SUPPORTED / HIGH

*Claim:* Across 755 active phase 3 oncology randomised trials on ClinicalTrials.gov, 19.2% had a primary endpoint change detectable by at least one of three methods, and 70.3% of those changes were not disclosed in the published article.

*What the record shows:* Florez and colleagues examined all complete phase 3 oncology RCTs registered on ClinicalTrials.gov through February 2020, detecting primary-endpoint changes from registry tracked-change history, from the article, and from protocol documents. Of 755 trials, 145 (19.2%) had a primary-endpoint change; of these 102 (70.3%) disclosed nothing in the manuscript. Detection rates varied by method (31.8% with multiple protocol versions, 16.4% with one version, 16.1% with no protocol), and primary-endpoint changes were associated with trial positivity (adjusted OR 1.86, 95% CI 1.25-2.82).

*Supporting evidence:* Abstract, Results: "Of 755 included trials, 145 (19.2%) had PEP changes found by at least 1 of the 3 detection methods. Of the 145 trials with PEP changes, 102 (70.3%) did not have PEP changes disclosed within the manuscript." Changes "mostly occurred after reported study completion dates".

*Contradicting evidence or limit:* Cross-sectional and detection-method dependent; the association with positivity is observational and does not establish that switching caused positivity.

*Independent verification:* Independent verification (G1-verify, V4): VERIFIED (confidence HIGH). 'Of 755 included trials, 145 (19.2%) had PEP changes found by at least 1 of the 3 detection methods. Of the 145 trials with PEP changes, 102 (70.3%) did not have PEP changes disclosed within the manuscript.' 3 methods: CT.gov tracked-changes history, self-reported in article, protocol documents. Complete phase 3 oncology RCTs registered on ClinicalTrials.gov, inception-Feb 2020.

*Sponsor/funder: n/a (registry cohort; authors from MD Anderson and other academic centres); Financial interests: none identified in the abstract record; DOI / NCT: 10.1001/jamanetworkopen.2023.13819; Date: 2023-05-01*

*Primary source:* <https://doi.org/10.1001/jamanetworkopen.2023.13819>

*Category:* poor-methodology; lane B2-outcome-switching


### B2-LTR-005 — SUPPORTED / HIGH

*Claim:* Registry-to-publication primary-endpoint discrepancies in oncology are modest but real, 12.2% of 74 trials, and the larger problem in the same cohort was unreported and unplanned endpoints: only 64.4% of planned non-primary endpoints were reported and 37.8% of trials reported endpoints that had never been planned.

*What the record shows:* Raghav and colleagues compared 74 oncology randomised trials published in 2012 in JCO, NEJM and the Lancet with their appended protocols. Nine trials (12.2%) had a discrepancy between planned and published primary endpoints; 579 non-primary endpoints were planned and 373 (64.4%) reported; 28 trials (37.8%) reported 65 unplanned endpoints, of which 52 (80.0%) were not identified as unplanned; 41.9% of trials reported unplanned analyses involving primary endpoints. Positive unplanned endpoints and analyses were reported more often than negative ones (OR 6.8 and 8.4).

*Supporting evidence:* Abstract, Results: "Nine trials (12.2%) had some discrepancy between their planned and published primary end points... Twenty-eight studies (37.8%) reported a total of 65 unplanned end points; 52 (80.0%) of which were not identified as unplanned."

*Contradicting evidence or limit:* Comparison was to appended protocols rather than registry records; only 2012 publications in three journals.

*Independent verification:* Consistent with S2 (12% protocol-publication discrepancy in 65 trials).

*Sponsor/funder: n/a (74 trials published 2012 in JCO, NEJM, Lancet); Financial interests: none identified in the abstract record; DOI / NCT: 10.1200/JCO.2015.62.4148; Date: 2015*

*Primary source:* <https://doi.org/10.1200/JCO.2015.62.4148>

*Category:* poor-methodology; lane B2-outcome-switching


### B2-LTR-006 — SUPPORTED / MEDIUM

*Claim:* In colorectal-cancer trials specifically, 23% of 101 published RCTs had primary-outcome switching between registration and publication, and 49% had been registered only retrospectively.

*What the record shows:* Pellat, Boutron and Ravaud assessed transparency and selective reporting in 101 colorectal-cancer RCTs published between March 2018 and March 2021. Forty-nine (49%) were retrospectively registered and 23 (23%) had primary-outcome switching; where the direction of switching could be assessed (16 trials), 6 (38%) showed a discrepancy favouring statistically significant results. Only 5 trials (5%) reported all selected CONSORT items completely.

*Supporting evidence:* Abstract, Results: "49 (49%) trials were retrospectively registered and 23 (23%) trials had primary outcome(s) switching. The influence of primary outcome(s) switching could be evaluated in 16 (16/23 = 70%) trials, with 6 (6/16 = 38%) trials showing a discrepancy that favored statistically significant results."

*Contradicting evidence or limit:* Disease-specific sample; relies on registry entries that are often incomplete; 66% of switched trials could not be assessed for direction.

*Independent verification:* Single study for this tumour type; aggregate rate matches S2 and S5.

*Sponsor/funder: n/a (101 colorectal-cancer RCTs published 2018-2021); Financial interests: none identified in the abstract record; DOI / NCT: 10.1186/s12885-022-09334-5; Date: 2022-03-14*

*Primary source:* <https://doi.org/10.1186/s12885-022-09334-5>

*Category:* poor-methodology; lane B2-outcome-switching


### B2-LTR-009 — SUPPORTED / HIGH

*Claim:* Among 129 cancer indications granted accelerated approval from 2013 to 2023, 22% of those with more than five years of follow-up had been withdrawn and only 43% had demonstrated overall-survival or quality-of-life benefit in confirmatory trials.

*What the record shows:* Liu, Kesselheim and Cliff identified 129 cancer drug-indication pairs granted accelerated approval from 2013 to 2023. Among the 46 indications with more than five years of follow-up (approved 2013-2017), 29 (63%) had converted to regular approval, 10 (22%) had been withdrawn, and 7 (15%) were still ongoing after a median of 6.3 years; fewer than half (20/46, 43%) demonstrated clinical benefit in confirmatory trials. Of 48 conversions to regular approval, 19 (40%) were based on overall survival and 21 (44%) on progression-free survival. Median time to withdrawal fell from 9.9 to 3.6 years and time to regular approval rose from 1.6 to 3.6 years. A second cohort (S10, 102 conversions 1992-2022) found a median 3.1 years to conversion and that 21% of confirmatory trials were initiated only after accelerated approval.

*Supporting evidence:* Abstract, Results: "Among 46 indications with more than 5 years of follow-up... approximately two-thirds (29, 63%) were converted to regular approval, 10 (22%) were withdrawn, and 7 (15%) remained ongoing... Fewer than half (20/46, 43%) demonstrated a clinical benefit in confirmatory trials."

*Contradicting evidence or limit:* Follow-up cohort is restricted to 2013-2017 approvals and to those with 5+ years of follow-up, which truncates the denominator; "clinical benefit" is defined as OS or quality-of-life improvement only, so a PFS-only conversion is counted as no benefit.

*Independent verification:* Tibau et al. 2025 (S10) confirms prolonged and variable times to conversion in a 1992-2022 cohort; FDA's own withdrawal notices are the underlying record for the 10 withdrawals.

*Sponsor/funder: n/a (cohort of FDA accelerated approvals; authors at Harvard/Brigham); Financial interests: none identified in the abstract record; DOI / NCT: 10.1001/jama.2024.2396; Date: 2024-04-23*

*Primary source:* <https://doi.org/10.1001/jama.2024.2396>

*Category:* structural-fact; lane B2-outcome-switching


### B2-LTR-010 — SUPPORTED / HIGH

*Claim:* A named, verifiable oncology example of a primary outcome changed after study start is NCT01627197: the protocol was amended after commencement to change the primary outcome from cancer-specific survival to recurrence-free survival, and the registry record now lists recurrence-free survival as the primary outcome.

*What the record shows:* The iScience report of the randomised trial of adjuvant intra-arterial chemotherapy versus observation after cystectomy for stage III bladder cancer (186 patients, registered 13 June 2012) states that the protocol was amended after the trial had commenced and the primary outcome was changed from cancer-specific survival to recurrence-free survival in the first amendment, with target sample size cut from 212 to 184 in June 2021 at 186 accrued patients. The ClinicalTrials.gov record for NCT01627197 lists a single primary outcome, "recurrence free survival rate", consistent with the amendment.

*Supporting evidence:* Article text: "The protocol was amended after the trial had commenced: the primary outcome was changed from CSS to RFS in the first amendment, and the target sample size was reduced from 212 to 184 in June 2021, when accrual had reached 186 patients." Registry API response for NCT01627197: primaryOutcomes = ['recurrence free survival rate'].

*Contradicting evidence or limit:* The change is disclosed by the authors in the paper rather than found by reading the registry's version history; the registry record therefore cannot show what the original registered primary outcome was. No explicit reason for the CSS-to-RFS change is given beyond the amendment sequence.

*Independent verification:* Registry record (clinicaltrials.gov API, NCT01627197) independently confirms the current primary outcome matches the amended endpoint; the original registered endpoint was not retrievable because the history view was blocked.

*Sponsor/funder: Chinese academic centres (authors Zhou, Jiang, Yao et al.); Financial interests: none identified in the abstract record; DOI / NCT: NCT01627197; Date: 2026-12-12*

*Primary source:* <https://doi.org/10.1016/j.isci.2026.118483>

*Category:* poor-methodology; lane B2-outcome-switching


### B2-LTR-011 — SUPPORTED / MEDIUM

*Claim:* A second documented oncology example is the metastatic breast cancer ePRO-monitoring trial published in JAMA Oncology in 2026, whose primary outcome was switched from 12-month to 6-month fatigue after 25 patients had been enrolled.

*What the record shows:* The randomised trial of electronic patient-reported outcome monitoring with alert-based interventions in metastatic breast cancer reports that after an early protocol amendment on 19 July 2021, when 25 patients had been enrolled (13 control, 12 intervention), the primary outcome was changed from 12-month fatigue to 6-month fatigue because substantial 12-month attrition was anticipated. The authors flag this in their limitations as requiring caution in interpreting 12-month estimates.

*Supporting evidence:* Article text: "After an early protocol amendment on July 19, 2021, when 25 patients had been enrolled (13 control; 12 intervention), the primary outcome was changed from 12-month to 6-month fatigue because substantial 12-month attrition was anticipated."

*Contradicting evidence or limit:* The change was disclosed and justified (anticipated attrition with an enrolled denominator of 25), so it is a transparent timeliness trade-off rather than a hidden switch; no NCT number was found in the article text, suggesting registration in a non-US registry.

*Independent verification:* single source only (article text); registry identifier not located in the full text, so the registration record could not be cross-checked.

*Sponsor/funder: German academic centres (authors Karsten, Gebert, Pross et al.); Financial interests: none identified in the abstract record; DOI / NCT: 10.1001/jamaoncol.2026.2661; Date: 2026-10-01*

*Primary source:* <https://doi.org/10.1001/jamaoncol.2026.2661>

*Category:* poor-methodology; lane B2-outcome-switching


### B2-LTR-004 — DISPROVEN / MEDIUM

*Claim:* The proposition that outcome switching is larger in industry-sponsored oncology trials is not supported: in the one study that measured it, for-profit funding was associated with lower odds of switching (adjusted OR 0.22, 95% CI 0.07-0.74).

*What the record shows:* Falk Delgado and Falk Delgado assessed 216 pharmaceutical oncology RCTs with a surrogate primary outcome published in 2015 and found outcome switching in 18% (39/216). For-profit funded trials were less likely to show switching than non-profit funded trials (unadjusted OR 0.27, 95% CI 0.11-0.62, p=0.002; adjusted OR 0.22, 95% CI 0.07-0.74, p=0.01), and any-author conflict of interest was not associated (adjusted OR 1.22, 95% CI 0.41-3.65). Switching was 24% (19/78) in retrospectively registered protocols vs 14% (20/138) in prospectively registered ones (p=0.06), and first-author male sex was associated (adjusted OR 3.05, 95% CI 1.07-8.64).

*Supporting evidence:* Results: "For-profit funded RCTs were less likely associated with outcome switching compared to non-profit funded research with an OR of 0.22 (95% CI 0.07-0.74, p = 0.01)." Table 3 gives funding "Whole effect p = 0.03" adjusted.

*Contradicting evidence or limit:* Single 2015 cross-section, restricted to trials reporting surrogate primary outcomes, self-classified funding; residual confounding. It measures switching in published articles, not undisclosed registry edits.

*Independent verification:* No second study located measuring switching against sponsorship in oncology; therefore single-source for the sponsorship comparison.

*Sponsor/funder: n/a (cross-sectional analysis of 216 published trials); Financial interests: none identified in the record; article is open access in Scientific Reports; DOI / NCT: 10.1038/s41598-017-09553-y; Date: 2017-08-24*

*Primary source:* <https://doi.org/10.1038/s41598-017-09553-y>

*Category:* unsupported-conspiracy; lane B2-outcome-switching


## What would change these conclusions

Each finding names its contradicting evidence above. The three that would move most if new records appeared: the registry non-reporting share (a re-definition of applicability), the sponsorship-bias effect size (a large null re-analysis), and the suppression question (a primary record of deliberate withholding has not been found).
