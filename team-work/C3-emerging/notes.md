# C3 — Notes: dead ends, blocked fetches, what I could not verify

## Blocked or partial fetches

- **Nature Biotechnology 2014 (Hay et al., 10.1038/nbt.2786)** — nature.com returned only cookie-consent/navigation chrome; no abstract or tables. Metadata (title, authors, date, journal, volume/pages) confirmed three ways: OpenAlex, PubMed (PMID 24406927), Crossref via DOI resolution. The 5.1% oncology / 9.6% overall figures were taken from the same research series' downloadable reports (BIO 2016 and BIO 2021 PDFs, both fetched and text-extracted), which restate them on a newer decade of data. **The exact percentage table inside the 2014 paper itself was not read.**
- **Crossref API** returned HTTP 429 (rate limit, empty body) for every `/works/<DOI>` request at the start of the session, including with a polite User-Agent. Worked around with OpenAlex + NCBI E-utilities.
- **BIO 2016 report** — direct bio.org legacy URL returned 404; the `go.bio.org` rs/490-EHZ-999 path worked (4.1 MB PDF). 2021 report is at the same path pattern with a different filename.
- **Prinz/Schlange/Asadullah 2011 (Bayer)** — Nature Reviews page only read via search snippet; the "~25% validated" figure is quoted verbatim inside the Begley & Ellis text I did fetch [S6], which is why it is graded as corroborated only through S6.
- **Leenaars 2019 full text** — Springer abstract fetched; the PMC mirror (PMC6637238) returned a near-empty page. I therefore could not extract a cancer-specific concordance sub-figure from that review; only its headline range (0–100%) and its conclusion that the evidence is unreliable.

## What I could NOT verify

1. **Any single credible number for animal-to-human predictive success in oncology.** The one systematic review I could verify refuses to give point estimates and says the evidence base is too biased. I report this as UNRESOLVED (C3-LTR-012) rather than borrowing a number from a secondary review. Anyone quoting "animal models predict human results X% of the time" for cancer should be asked for the primary analysis.
2. **A confirmatory phase 3 result for any mRNA cancer vaccine.** Phase 3 NCT05933577 for intismeran autogene shows ACTIVE_NOT_RECRUITING with a primary completion date of 2029-10-26 and `hasResults: false` in the registry as of 2026-12-31. I found no posted phase 3 efficacy readout.
3. **A phase 3 result for a solid-tumour CAR-T.** I searched and found only single-arm accelerated-approval evidence and phase 1/2 cohorts (the approved engineered cell therapy is a TCR-T, not a CAR-T). Absence of evidence in my search is not proof that no such trial exists — flagging as a limitation.
4. **Whether the KEYNOTE-942 result has been updated** beyond the Lancet 2024 report (longer follow-up, or a later analysis). I did not find a follow-up publication with a mature RFS readout.
5. **Retraction or correction of any preclinical CD47 paper.** I searched for one and found none; the magrolimab story is a failure of efficacy, not a retraction. I did not run a full Retraction Watch CSV sweep, so treat "no retraction found" as "none identified in the sources I fetched".
6. **DYNAMIC's registry NCT number.** The NEJM abstract's trial registration was not captured in the text I fetched; rather than guess an NCT I left `doi_or_nct` as the DOI. (Contrast: tarlatamab's NCT05060016 comes straight from the FDA approval page.)

## Method notes / self-checks

- Haslam & Prasad's checkpoint-inhibitor numbers (43.63% eligible / 12.46% responding) are **already** C1-LTR-009 and C1-LTR-010. I kept them out of `findings.json` and cite them only as corroboration in the report; my precision-oncology finding uses Marquart 2018's genome-informed definition, which C1 does not carry.
- The 2014-to-2021 shift in which disease area is "worst" (oncology 5.1% → urology 3.6%) is reported rather than smoothed over; it is a real disagreement between successive versions of the same series.
- All three phase 3 failures/negatives cited (ENHANCE, ENHANCE-2, and the ctDNA non-inferiority result) are graded on primary publications plus ClinicalTrials.gov status strings I fetched directly ("Study discontinued due to futility based on a planned analysis").
- Evidence-grade discipline: C3-LTR-003 and C3-LTR-004 are explicitly labelled as cell and animal findings; C3-LTR-007/008/009/013 are labelled phase 2b/phase 2/single-arm/phase 1. None is described as a proven human treatment.

## My next three questions

1. **Does any oncology biomarker-selected programme have a *randomised* phase 3 win that closes the loop on the 15.9% biomarker LOA figure?** If biomarker-selected programmes do succeed roughly three times as often (BIO 2021: 15.9% vs 5.3%), the "translation gap" is partly a *patient-selection* gap — testable against the FDA approval record 2015–2026.
2. **What happened to the confirmatory trials for the 2024 accelerated approvals?** Tarlatamab (DeLLphi-304) and afami-cel were approved on 44–99 patients. Whether the confirmatory phase 3 read out positive or negative is the single most informative fact about whether "accelerated approval on a single arm" is a reliable signal in solid tumours.
3. **Is there a documented case with an actual retraction/correction attached to the hype?** I used magrolimab (no retraction). A stronger item for the project might be an experimental cancer therapy whose supporting paper was formally corrected or retracted before or after a failed trial — searching Crossref `update-to` relations for retracted preclinical papers that were cited in a terminated trial would answer this properly.
