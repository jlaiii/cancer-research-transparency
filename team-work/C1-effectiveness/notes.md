# C1 — Notes: dead ends, blocked fetches, unverified items

## Blocked / degraded fetches

- **Crossref REST API returned HTTP 429 (Too Many Requests)** on 13 of 16 DOI metadata lookups in one batch (1 req/sec with User-Agent still throttled). Fallback: publication dates taken from Europe PMC `firstPublicationDate` for the same PMIDs. No DOI titles were invented; every DOI used resolved through Europe PMC.
- **Paywalled full texts** (NEJM, Lancet, JCO, Blood, BMJ, JAMA Oncology): not retrieved. Consequence: all effect sizes, funding statements and COI disclosures are at **abstract level only**. I have written "funding/COI statement not in the indexed abstract" rather than paraphrasing a disclosure I did not read. Registry sponsor of record was fetched from ClinicalTrials.gov API v2 instead (NCT01844505, NCT02511106, NCT02348216).
- **NCI PDQ pages**: fetched via web extract; only the head/tail of each page was returned inline (50k chars saved to disk). The quoted sentences (testicular, Hodgkin, childhood ALL) were in the returned portion and are verbatim from the page text.

## Candidates tested and rejected (dead ends)

- **MYSTIC (durvalumab ± tremelimumab, first-line NSCLC)** was checked as a possible "PFS gain without OS gain" example and **failed the test**: progression-free survival with the combination was numerically *worse* than chemotherapy (3.9 vs 5.4 months; HR 1.05, P=0.71) and the trial missed its primary endpoints (JAMA Oncol 2020, 10.1001/jamaoncol.2020.0237). Recorded as a negative trial, not used for the endpoint claim.
- **Lapatinib + capecitabine (Geyer 2006, 10.1056/NEJMoa064320)** showed time-to-progression 8.4 vs 4.4 months (HR 0.49) but the published abstract reports **no overall-survival analysis** (immature at early reporting). It cannot be used to assert "PFS gain, no OS gain" without the later OS report, so it was excluded.
- **Does bevacizumab's 2011 FDA withdrawal of the breast-cancer indication** count as documented regulatory evidence of a failed surrogate? Not verified in this lane — no FDA notice or drugs@FDA record was fetched. The claim is therefore **not made** in the report; E2100's own stated conclusion ("PFS, but not OS") carries the point. *Next step: fetch the FDA withdrawal notice.*
- **Colorectal adjuvant chemotherapy** (stage III, e.g. FOLFOX) was in the suggested question list but no primary source with a cure/absolute benefit figure was fetched; left out rather than quoted from memory.
- **EMA/FDA-era comparison**: the Davis BMJ cohort covers 2009-2013 approvals only. No peer-reviewed estimate covering approvals after 2015 was fetched, so the "median 2.7 months" figure is not current-generation-specific.

## What could NOT be verified

1. **Absolute 10-year overall-survival percentages for trastuzumab (HERA).** The abstract gives death HR 0.74 and 10-year DFS percentages (63% vs 69%) but not 10-year OS percentages. Report uses HR and DFS only. Absolute OS gain is therefore unquantified here.
2. **A chemotherapy-era 5-year survival figure for advanced melanoma** to anchor the CheckMate 067 comparison. Only the in-trial ipilimumab arm (26%) was available. The specific contrast "52% vs historical chemotherapy ~5-10%" is **UNVERIFIED** and not quoted; the clean chemo-controlled comparison in this lane is KEYNOTE-024 (31.9% vs 16.3%) [S2], with the 66% crossover caveat.
3. **Sponsor/funding statement for HERA** (BIG 1-01) — abstract does not state it; not retrieved.
4. **Any later replication of the Haslam/Prasad proportions** (e.g., 2020-2024 updates). The 4.90% and 12.46% figures are 2018 estimates from modelled eligibility × label response rates.
5. **Individual trial-level QoL for a non-bevacizumab agent.** All three QoL-null/QoL-worse trials in this lane involve bevacizumab (E2100, RTOG 0825, EORTC 26101). The class concentration is a genuine finding but limits generalisation; the aggregate EMA estimate (7/68 indications with QoL improvement) is the broader check.

## Grading rationale

The brief requires CONFIRMED = primary record + independent corroboration. A single phase 3 publication (even a landmark NEJM trial) was graded **SUPPORTED / HIGH** unless a second independent record corroborated the number. CONFIRMED was reserved for: ZUMA-1 (independent real-world cohort, 5-y OS 40% vs 42.6%), RTOG 0825 (dedicated PRO publication), EORTC 26101 (separate HRQoL publication), E2100 (companion HRQL publication) and the curative-chemotherapy finding (NCI PDQ + two independent reviews). This keeps the grade honest about what is single-source.

## Laboratory vs human flagging

No laboratory, animal or in-vitro finding is used anywhere in this lane. The only phrase that could be misread is "curative potential" in the ZUMA-1 conclusion — that is the authors' phrasing of a **single-arm human phase 2 result** at 5 years, and it is reported here with the no-control-arm caveat and the 16.2% non-relapse mortality counterweight. Nothing in this lane should be cited as preclinical evidence of efficacy.

## Method note for the parent

Sponsorship: all five landmark modality trials are industry-sponsored or industry-collaborative (BMS, Merck, AstraZeneca, Kite/Gilead; HERA sponsor not captured). This is a funding fact, not a misconduct finding; the effect sizes reported are the sponsors' own trial results and are large. No claim of suppression, hidden cure, or intentional endpoint manipulation is made or supported by anything in this lane. Endpoint divergence is labelled `structural-fact`, not misconduct.

## Next 3 questions

1. **Does PFS-without-OS translate systematically into approvals?** Replicate the Davis BMJ method for FDA 2015-2025 oncology approvals (including the 12% single-arm figure), and count how many were approved on a surrogate with no OS benefit shown after ≥3 years. This is the natural bridge to B2/C2, not a duplicate of them.
2. **What is the distribution of absolute OS gains for the 2015-2025 immunotherapy/ADC generation?** The 2.7-month median comes from 2009-2013 approvals; the field's defenders would argue it is obsolete. An equivalent modern estimate is the missing number in this lane.
3. **Is quality of life measured and reported at all, and does it match label claims?** The EMA 10% figure versus the three trial-level nulls here suggests a reporting/endpoint-selection question: how often is QoL a pre-specified secondary endpoint, and how often is a null QoL result published versus omitted? Would need a trial-registry audit against publications.
