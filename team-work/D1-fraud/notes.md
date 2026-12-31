# D1 — Notes: dead ends, blocked fetches, unresolved items

## Corrections to the brief's premises (verified)

1. **mSphere vs mBio.** The Bik, Casadevall & Fang 2016 study is *mBio* 7(3):e00809-16, doi:10.1128/mBio.00809-16, published 7 June 2016 [S1]. No *mSphere* version exists; the bioRxiv preprint is 10.1101/049452 (20 April 2016).
2. **"Six papers in one laboratory."** DFCI's 22 January 2024 statement covered 6 requested retractions **plus 31 corrections**, 37 papers in total, across four researchers (Glimcher, Hahn, Ghobrial, Anderson), with 16 further papers under review because the data came from other labs and 3 with no anomalies [S2][S3].
3. **Potti and the $112.5m settlement.** The DOJ settlement (25 March 2019) concerns a Duke research technician in the Airway Physiology Laboratory (widely reported as Erin Potts-Kant), 30 grants, 2006–2018, relator Joseph Thomas, $33.75m relator share [S12]. It is not a Potti settlement. Potti's record is the ORI finding of 9 November 2015 [S11].

## Blocked or failed fetches

- **AACR (Cancer Research) notice pages: HTTP 403 and Cloudflare bot check**, both with curl (Mozilla UA) and with a real browser session that waited through the verification page. The Cancer Research notice wording quoted in report/findings therefore comes from the publisher-page text returned in web-search results (article 84/6/940 and 84/6/939), not from a successful direct page fetch. Bibliographic facts (date 15 March 2024, volume/issue/pages, DOI, retraction-notice type) were confirmed from PubMed records 38486482–38486489. The Science [S4] and Leukemia [S9] notices were fetched in full from the publisher, so the substance of D1-FRAUD-003 does not depend on the blocked pages.
- **Retraction Watch CSV mirror: HTTP 404** at `https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retractionwatch.csv` (brief's recipe). Could not run an independent count of "Paper Mill" tags; relied on the BMJ study's own description of its training data [S17][S18].
- **bioRxiv PDF** of the Bik preprint returned a 17-byte file (bot protection); the published PMC text was used instead.
- **Crossref API** intermittently returned empty bodies for some DOIs (rate limiting with 1 req/sec spacing); retries for the BMJ, Tumor Biology and Bozzo records were not completed, but those records' dates were taken from the publisher/PubMed pages.
- **DFCI institutional statement**: no DFCI-hosted press release or report was found; the statement is Barrett Rollins's emailed text quoted by Science and the Harvard Crimson. No DFCI misconduct finding has been published.

## What could NOT be verified

- **The "cancer biology percentage" in Bik et al. (2016).** The paper reports 3.8% overall, per-journal rates (0.3%–12.4%) and a 4.4% mean across journals in the last decade; it does **not** report a single cancer-biology aggregate. The supplementary table (Table S1) that would allow one to compute it was not retrieved. Any figure such as "4.9% in cancer biology" should not be attributed to this paper without the supplement.
- **How many of the 2024 retractions are consequences of the specific 2024 allegations.** Nine 2024 retraction notices list one of the four researchers as author (Glimcher 1, Hahn 1, Anderson 7), but older papers can be retracted in 2024 for reasons unrelated to the January 2024 blog post; no per-paper causal statement exists.
- **Whether the DFCI authors agreed with all retractions.** The Science notice records Claudio Hetz's disagreement; for the Cancer Research and Leukemia notices the response status varies (authors requested some; Anderson did not respond to the Leukemia correspondence).
- **The true prevalence of paper-mill papers.** 9.87% is a model flag rate with an author-estimated ~30% false-positive share at 10% prevalence; the true prevalence is unknown.
- **Potti patient litigation outcomes** (the clinical-trial lawsuits) were not examined and are outside the verified record here.
- **The peak-year figure in the retraction-trend preprint** is internally contradictory (2019 vs 2022); treated as unresolved.
- **Paper-mill attribution for the CMAR case**: the notice documents cross-paper image duplication; the "Paper Mill" label is Retraction Watch's, seen only through a secondary source.

## Next three questions

1. Retrieve Bik et al. Table S1 and compute a defensible field-level rate (cancer-biology-labelled journals vs the rest), so the "cancer biology rate" question can be answered from the primary data rather than left open.
2. Get the AACR notices through a non-Cloudflare route (e.g., PubMed Central deposit, publisher's own PDF, or a library proxy) and check whether any Cancer Research notice uses the words "falsification" or "misconduct" — the distinction matters for grading.
3. Obtain the DFCI internal review outcome (if published in 2024–2026) and a per-paper list of the 37 papers to test whether the 6-retraction/31-correction split matches what journals actually published.
