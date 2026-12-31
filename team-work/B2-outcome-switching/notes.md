# Notes — Lane B2

## Dead ends and blocked fetches

1. **ClinicalTrials.gov "History of Changes" (the requested artifact).** Three routes, all blocked:
   - `https://clinicaltrials.gov/api/int/studies/NCT00028990/history` → **HTTP 403 Forbidden**
     (134-byte HTML block page). Tried the same pattern on NCT06425991 → 403.
   - `https://clinicaltrials.gov/study/NCT06425991?tab=history` in a headless browser → stuck on the
     "Checking your browser before accessing clinicaltrials.gov ... Click here if you are
     automatically redirected after 5 seconds" interstitial; clicking the page and waiting 14 s did
     not clear it. The `?viewType=Card` variant returns only the glossary text through an HTML
     extractor, i.e. the history panel is client-rendered.
   - `https://clinicaltrials.gov/ct2/history/NCT00028990` → 301, no content.
   The API v2 study record (`/api/v2/studies/NCT...`) works fine (HTTP 200) but returns only the
   current protocol, not version history. Fallback used: two published disclosures of
   post-commencement primary-endpoint changes (NCT01627197, iScience 2026; a JAMA Oncology 2026
   breast-cancer ePRO trial), clearly labelled as published disclosures rather than registry reads.

2. **fda.gov originals for the 2011 Avastin decision are gone.** `fda.gov/downloads/NewsEvents/
   Newsroom/UCM280546.pdf` (the 69-page Commissioner's decision) and the press-release page both
   return **HTTP 404**. Workarounds that worked: Internet Archive capture of the FDA press release
   (2011-11-20), FDA's own OND memorandum still live at `fda.gov/media/79525/download`, and the
   Federal Register notice 77 FR 11554. The KFF mirror of the Commissioner's decision
   (`kff.org/wp-content/uploads/sites/2/2011/11/ucm280546.pdf`) reached the server but the text
   extractor returned HTTP 422 "content could not be extracted", so the 69-page opinion itself was
   not read; the 0.9/1.2/2.9-month confirmatory-trial figures come from the OND memo.

3. **Supplement downloads.** Europe PMC `supplementaryFiles` for PMC10193180 (Florez 2023) timed out
   at 60 s; for PMC5569019 (Falk Delgado 2017) the zip arrived truncated. Both would have contained
   trial-level NCT lists — the fastest route to a verified list of switched-outcome NCTs.

4. **Kim & Prasad 2015 (JAMA Intern Med) surrogate-endpoint paper** could not be pulled: the DOI I
   first tried (10.1001/jamainternmed.2015.5866) is not in Crossref; the real DOI is
   10.1001/jamainternmed.2015.5868, but the record has no abstract (research letter) and no PMC full
   text, so the exact stat was not verified and is deliberately not cited.

5. **Florez 2023 "time to confirmatory study initiation" companion** (Jazowski et al., JAMA Intern
   Med 2023, 10.1001/jamainternmed.2023.0777) returned an empty abstract from Europe PMC; not used.

6. **Own-registry inconsistency scan (small, negative).** Sampled 40 phase 3 cancer trials with
   results on ClinicalTrials.gov and compared protocol-registered primary outcomes with the primary
   outcomes carrying results; 7 had both modules parseable and none showed a token-overlap mismatch.
   Sample far too small to conclude anything; recorded here only so nobody repeats it.

## What I could not verify

- The two named NCT registry-history examples the brief asked for. NCT01627197 is corroborated
  (article text + current registry record agrees with the amended endpoint), but the *original*
  registered endpoint is unread from the registry.
- Whether endpoint switching differs by sponsorship in any population other than the 216-trial
  2015 oncology cross-section [S4]. No second oncology study measured sponsorship against switching.
- A precise, consensus definition of "share of oncology approvals based on surrogates". The 27% OS
  figure [S7] is one author's appraisal of 161 solid-tumour approvals; other papers count approvals,
  indications, or accelerated conversions, so the denominators are not interchangeable. I reported
  each number only within its own sample.
- Kim & Prasad's widely quoted 2015 survival-translation figure (see dead end 4).

## Next three questions for the parent / follow-on work

1. Pull the Florez 2023 supplementary appendix (trial-level list of the 145 primary-endpoint-change
   trials with NCT numbers) and check each against an archived 2008-2010 snapshot of the
   ClinicalTrials.gov record via the Wayback Machine — that converts the 19.2% into a verifiable,
   named list without touching the blocked history API.
2. Does the direction of switching differ by trial positivity once funding is controlled? Falk
   Delgado [S4] and Florez [S5] use different designs; a pooled analysis with funding × positivity
   interaction would settle whether industry's lower switching rate is compositional.
3. For accelerated approvals, what share of withdrawn indications had confirmatory trials that were
   *completed and negative* versus *never properly initiated*? Tibau [S10] gives 21% post-approval
   initiation; the withdrawal cohort in Liu [S9] gives 10 of 46 — the overlap is the actionable
   number for a regulator.
