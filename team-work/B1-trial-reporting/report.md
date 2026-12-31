# Lane B1 — Do completed cancer trials post results? Registry counts, timeliness, sponsor differences, and what enforcement actually happens

**Scope:** whether completed cancer trials report results to ClinicalTrials.gov and publish; who the non-reporters are; the legal requirement and real enforcement. Selective outcome reporting / endpoint switching is Team B2 and is not covered here.

**Bottom line:** two-thirds of completed interventional cancer trials with a primary completion date in 2016–2021 have no results posted on ClinicalTrials.gov — 8,620 of 13,086 (65.9%) in an original count run for this report [S1]. Of the trials that did post, the median lag from primary completion to results first posted was 538 days, and only 11.0% met the one-year statutory deadline [S1]. Industry sponsors posted results *more* often than academic sponsors, which is the opposite of the common assumption. Over roughly eighteen years, FDA has issued 11 notices of noncompliance and, on the public record, has never levied a civil monetary penalty [S4][S5][S6].

---

## 1. The registry count (reproducible)

Query (ClinicalTrials.gov API v2, executed 2026-12-31, all pages retrieved with `pageToken`):

```
https://clinicaltrials.gov/api/v2/studies?query.cond=cancer
  &filter.overallStatus=COMPLETED
  &filter.advanced=AREA[StudyType]INTERVENTIONAL AND
                   AREA[PrimaryCompletionDate]RANGE[2016-01-01,2021-12-31]
  &pageSize=1000
  &fields=NCTId,BriefTitle,OverallStatus,HasResults,LeadSponsorName,LeadSponsorClass,
          PrimaryCompletionDate,PrimaryCompletionDateType,ResultsFirstPostDate,
          ResultsFirstPostDateType,StudyType,Phase,EnrollmentCount,StartDate,CompletionDate
  &countTotal=true
```

`countTotal` = **13,086**. All 14 pages were downloaded and `hasResults` read off each study: **4,466 with results (34.1%) / 8,620 without (65.9%)** [S1]. The sum matches the API's own `countTotal`, and a `filter.advanced=...AREA[HasResults]true` query returns the same 4,466. Every study's `primaryCompletionDateStruct.type` is `ACTUAL`, so these are real, not projected, completion dates.

| Completed interventional cancer trials, primary completion date | N | Results posted | % posted | No results | % no results |
|---|---|---|---|---|---|
| PCD 2016–2021 (all phases) | 13,086 | 4,466 | 34.1% | 8,620 | 65.9% |
| PCD ≤ 2020-12-31 (deadline ≥5 yrs past) | 10,905 | 3,745 | 34.3% | 7,160 | 65.7% |
| PCD ≤ 2020-12-31, excluding phase 1 only | 8,845 | 3,375 | 38.2% | 5,470 | 61.8% |
| PCD ≤ 2020-12-31, phase 2 or 3 only | 3,621 | 2,125 | 58.7% | 1,496 | 41.3% |
| Phase 1 only (reference) | 2,060 | 371 | 18.0% | 1,689 | 82.0% |

**Caveats that matter more than the headline.** (a) `hasResults=false` means *no results section*, not "no result exists" — three of our named examples below were published in journals while their registry entries stayed empty [S7][S8][S9]. (b) FDAAA 801 applies only to *applicable clinical trials*: interventional drug/biological/device studies with a U.S. site (or a U.S.-manufactured product, or an IND/IDE), and — for drugs and biologics — **phase 1 is excluded** by regulation [S2]. A registry query cannot distinguish applicable from non-applicable, so 65.9% is an upper bound on non-compliance, not a non-compliance rate. (c) `query.cond=cancer` is free-text condition matching; it picks up trials whose listed condition or keywords contain "cancer" and includes some non-oncologic studies that merely use cancer-related terms (e.g. one antithrombotic trial in cancer patients, NCT03045406) [S12]. (d) Many non-posters are foreign academic trials with no U.S. site — exempt under §11.22 [S2]. The phase-restricted rows and the sponsor split below are the ways to see through this.

## 2. Timeliness: the median trial posts 1.5 years late

For the 3,651 trials with results and full-precision dates on both ends, median `resultsFirstPostDate − primaryCompletionDate` = **538 days** (mean 751; IQR 405–958; 90th percentile 1,476). Only **11.0% posted within 365 days**; 1,327 (36.3%) took longer than two years. Twenty-two cases posted results *before* their recorded primary completion date — a registry data artefact worth flagging rather than interpreting. Month-only dates (3,298 of the sample) are excluded from this calculation [S1].

The legal deadline is one year after primary completion [S3]. So on this sample the deadline is met roughly one time in nine, and the median compliant-looking trial is about 173 days late.

## 3. Who does not post: industry vs academic

| Lead sponsor class | N | Results posted | Rate |
|---|---|---|---|
| Industry | 3,356 | 1,678 | 50.0% |
| Other (universities, hospitals, foundations) | 8,951 | 2,371 | 26.5% |
| NIH | 325 | 246 | 75.7% |
| Network | 207 | 142 | 68.6% |
| Other government | 207 | 7 | 3.4% |
| Federal | 31 | 19 | 61.3% |

The API's `LeadSponsorClass` has no "academic" category; U.S. universities and cancer centres fall into `OTHER`. To test whether the low `OTHER` rate is a foreign-exemption artefact, we isolated 18 large named U.S. academic sponsors (MD Anderson 162/256 = 63.3%, MSK 94/154 = 61.0%, Dana-Farber 68/109 = 62.4%, Mayo 42/96 = 43.8%, MGH 55/88 = 62.5%, Moffitt 37/67, Duke 20/71 = 28.2%, Johns Hopkins 41/64, WashU 31/66, City of Hope 26/60, UCSF 16/45, Stanford 22/38, Emory 21/41, Michigan 5/28 = 17.9%, Penn 12/40, Roswell Park 21/38, Northwestern 24/39, UW 28/40 = 70.0%): **725/1,340 = 54.1%** [S1].

So the corrected comparison is: large U.S. academic centres ≈54%, industry = 50%, NIH-funded = 76%. **Industry is not the laggard** — it is roughly at parity with major U.S. academic centres and behind only NIH. The supporters of the "industry hides its results" claim have to contend with that number; the honest framing is that *all* sponsor types under-report badly, and that the 26.5% figure for `OTHER` is dominated by non-U.S. sponsors who are largely outside the mandate. Note this is a posting-rate comparison, not a quality or completeness comparison, and it says nothing about selective outcome reporting (Team B2).

## 4. The legal requirement and what enforcement actually happens

**Statute and rule.** FDAAA 801 (2007) amended §402(j) of the Public Health Service Act (42 U.S.C. 282(j)) to require registration and results submission for applicable clinical trials; the Final Rule at 42 CFR Part 11 implements it [S3]. Applicability, 42 CFR 11.22(b): an applicable drug trial is interventional, **phase other than phase 1**, studies a U.S. FDA-regulated drug product, and has at least one U.S. site, a U.S.-manufactured exported product, or an IND number; device trials follow an analogous test without the phase exclusion [S2]. Results are due **one year after the primary completion date** for applicable trials, with narrow routes to delay (certification for an approval application, or an NIH-granted good-cause extension) [S3].

**Enforcement on the record.** FDA's public Notice of Noncompliance table lists **11 notices** ever issued, from Acceleron (4/27/2021) and Accuitis through FADOI (12/19/2024); the table's columns for several entries are blank [S4]. Independently, the registry itself carries an `fdaaa801Violation` flag on exactly **11 studies registry-wide** [S1] — the two records agree on the total. Within our 13,086-trial sample, exactly one study carries the flag (NCT03045406, a cancer-patient thrombosis trial; the violation was "resolved administratively") [S12] — and **none of the 8,620 completed cancer trials with no results carries one**.

The 2020 FDA guidance describes the escalation path (pre-notice letter → notice of noncompliance → 30 days → civil money penalties, injunction, criminal referral) and the penalty authority under FD&C Act §303(f)(3) [S5]. On whether a penalty has ever been imposed: a 2024 citizen petition to FDA states that "FDA has yet to levy a single civil money penalty against a noncompliant responsible party" and that it has never withheld grant money for this [S6]; university training material on the same statute states "FDA has, so far, not issued any civil monetary penalties" [S6]. We found no record of any penalty action, and no penalty appears anywhere on FDA's enforcement page [S4]. **Graded SUPPORTED, not CONFIRMED**, because both statements are secondary; the primary evidence is the absence of any listing.

That is the enforcement picture: 11 notices in ~18 years against a population in which our single query found 8,620 completed cancer trials without results, and zero monetary penalties on the public record. The gap is not a matter of interpretation.

## 5. Named long-overdue trials (completed, no results, all industry, all with U.S. sites)

| NCT | Sponsor | Phase / enrollment | Primary completion | Days overdue | Publication |
|---|---|---|---|---|---|
| NCT02106546 | AbbVie (veliparib, squamous NSCLC) | Phase 3, n=970, 38 U.S. sites | 2017-01-03 | 3,649 | J Clin Oncol 2021 (PMID 34436928) [S7] |
| NCT02032277 | AbbVie (veliparib + carboplatin/paclitaxel) | Phase 3, n=634 | 2016-03-18 | 3,940 | none linked |
| NCT01479244 | Galena Biopharma (NeuVax/nelipepimut-S) | Phase 3, n=758, 81 U.S. sites | 2016-09-21 | 3,753 | Clin Cancer Res 2019 (PMID 31036542) [S8] |
| NCT01480479 | Celldex Therapeutics (rindopepimut, ACT IV) | Phase 3, n=745, 88 U.S. sites | 2016-11 | 3,712 | Lancet Oncol 2017 (PMID 28844497) [S9] |
| NCT01072981 | NewLink Genetics (algenpantucel-L) | Phase 3, n=722 | 2016-05 | 3,896 | none linked |
| NCT01186991 | Genentech (onartuzumab) | Phase 2, n=185 | 2016-03 | 3,957 | none linked |

Each is interventional, phase 2 or 3, a drug or biological, sponsored by a company with U.S. sites — on its face an applicable clinical trial under §11.22, and each has been past its one-year deadline for six to ten years [S2]. Applicability is an inference from registry fields; we have not seen each sponsor's IND or site list, and the registry does not expose the IND number to confirm it.

## 6. The documented non-release case

The only cancer trial in the record with an FDA enforcement action is **NCT03099499**, "Single Agent ONC201 in Recurrent or Metastatic Endometrial Cancer" — phase 2, sponsor-investigator Gina M. Mantia-Smaldone, Fox Chase Cancer Center; terminated; primary completion 2020-09-09 [S10]. FDA issued a Notice of Noncompliance naming the investigator [S4]; the registry record now carries a violation annotation, "Failure to Submit. The entry for this clinical trial was not complete at the time of submission, as required by law," issued 2025-08-04 and posted 2025-09-03 [S10]. Results were first posted **2026-10-14 — 2,226 days after primary completion**. That is a documented case of a completed/modified cancer trial whose results were withheld from the registry for six years, established by the regulator's own notice and the registry's own annotation — not by press coverage [S4][S10].

**What I could not establish:** a case in which a *sponsor* (as opposed to an investigator) was documented as declining to publish results. Searches of the registry references fields and PubMed for the long-overdue trials turned up the opposite pattern far more often: results published in journals, registry entry left empty [S7][S8][S9]. "No linked publication" is not evidence of suppression — several of these trials report a null result that the sponsor had every commercial reason to bury, and did not.

## 7. Interpretation, with the limits stated

- **The registry count is not a misconduct count.** 65.9% includes exempt trials. The phase-2/3 subset still leaves 41.3% without results, and only 11% of posters met the deadline. The most defensible statement: *a large majority of completed cancer trials lack posted results at five-plus years past completion, and the shortfall is not explained away by the phase-1 and foreign-site exemptions alone.*
- **Under-posting is not unique to industry.** The most surprising number in this lane is the industry posting rate (50.0%) versus major U.S. academic centres (54.1%) and the `OTHER` class (26.5%).
- **The failure is structural, not a matter of a few bad actors.** Zero of 8,620 overdue cancer trials carry an FDA violation flag; the entire registry carries 11, all-time.
- **Nothing here supports "cures are being hidden."** Results of these trials were, where checked, published. The deficit is in the structured, legally mandated registry record — a compliance failure, not a secret.

*Next questions: (1) does posting rate differ when restricted to sponsors with a published paper for the trial? (2) do the same 8,620 differ in outcome direction — i.e. are negative-result trials less likely to post? (3) whether results appear in FDA review documents for the same products, which is a second, independent channel.*
