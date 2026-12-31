# F1 — Notes: dead ends, gaps, what I could not verify

## Dead ends and blocked fetches

- `https://www.cancer.gov/about-nci/budget/fact-book/data/appropriations` → **HTTP 404**. The live NCI Fact Book appropriation page is `.../fact-book/data/recent-fiscal-year` (used, S2) and `.../fact-book/historical-trends/bypass-appropriations` (indexed but not read).
- `https://officeofbudget.od.nih.gov/approp_hist.html` returned only a boilerplate frame; the actual data is in the PDFs linked from the FY27 cycle (S1).
- **Federal Register full text is captcha-blocked** when fetched as HTML (`/documents/full_text/text/2015/06/26/2015-15657.txt` returned an "official website of the United States government / Request Access" interstitial). The FR **API** (`/api/v1/documents/2015-15657.json`) works and returns the full abstract and dates, which is what I used. Lesson: for FR notices, use the API, not the HTML.
- The 2015 Kite notice names the patent family and HHS ref but **not the inventors**, and the full text (where inventors are listed) could not be read. So the "NCI surgery branch" attribution is inferred from the patent subject-matter (CD19 CAR, HHS ref E-042-2014) and other NIH notices in the same series, not quoted from this document.
- **Nivolumab CRADA**: no Federal Register notice found. FR searches for "nivolumab", "MDX-1106", "anti-PD-1 exclusive license" returned no NIH CRADA/licence notice (CRADAs are not published in the FR). I did not find an NIH press release for the BMS CRADA within the call budget, so that case is **UNVERIFIED** here and should not be cited as documented. A PubMed-indexed 2020 *Lancet Oncology* comment (PMID 32502441, DOI 10.1016/S1470-2045(20)30235-7) by Cleary and Ledley, "NIH funding for research underlying new cancer therapies", is the obvious pointer if another lane picks this up — but it is by the same authors, so it is not an independent source.
- **Ipilimumab / NCI role**: not verified. Its origin is Allison (UC Berkeley) → Medarex → BMS; the NCI role is a trial-sponsorship question (CTRP/ClinicalTrials.gov), not a licensing one, and I did not reach a primary document.
- **PhRMA oncology-specific R&D line**: the 2025 Annual Membership Survey PDF (S13) is indexed with a headline total ($104.3bn, 2024) but I did not extract the tables to confirm whether oncology is broken out; the search-index figure was corroborated by a secondary benchmark listing but not by reading the PDF. Treat as partial.
- IQVIA *Global Oncology Trends 2024* gives **cancer medicine spending** ($223bn in 2023), not R&D. Easy to confuse; flagged in the report.

## Sources that turned out to be the same source

- Galkina Cleary 2018 (PNAS) and the 2020 *Lancet Oncology* comment and the 2023 *JAMA Health Forum* article are all the same Bentley group. They corroborate each other's method but are not independent of it.
- Conti & David (F1000Research 2020) is the only authored, peer-reviewed rebuttal I found; it is an opinion/review, not a re-analysis. I did not find a formal journal letter replying to the PNAS paper itself (no PNAS letter DOI surfaced; Crossref/PubMed showed the PNAS paper had a "Comment in" only from the same authors' 2020 follow-up).

## Biggest surprise

Two corrections to the naive narrative. (1) Bayh-Dole leverage is tiny in money terms: only 0.23% of NIH project-years behind recent approvals produced a patent cited as protecting market exclusivity (S11). March-in reform is about a handful of drugs, not the system. (2) The "$100 billion of NIH money produced 210 drugs" headline is not what the PNAS paper says — the authors themselves say the funding was "focused primarily on the drug targets rather than on the NMEs themselves", and 90%+ of the linked papers are about targets (S6).

## Could not verify

1. Any oncology-specific industry R&D figure from an audited or trade-association table (only a peer-reviewed annual estimate in a commentary).
2. An executed NCI→Kite licence (only the prospective Federal Register notice).
3. NIH/BMS nivolumab CRADA primary document; NCI's role in ipilimumab.
4. Inventor names on the NCI CD19 CAR patent family.
5. Current list price of Xtandi from a primary CMS source (not fetched); the march-in documents reference high price but state no price figure.
6. Whether HHS's 2023–24 march-in framework was finalised or withdrawn after the 2024 election (the HHS letter only points to the NIST RFI).

## Next three questions (for whoever continues this lane)

1. **Follow the money to the clinic:** NIH RePORTER `meta.total` for NCI cooperative/clinical-trial funding in immuno-oncology 2010–2020 versus industry trial starts in the same period — do NCI trials lead or follow industry in the checkpoint and CAR-T classes?
2. **The executed licences:** NIH OTT's annual licensing reports / "Inventions and Patents" reports list executed exclusive licences (royalty income by licensee). Do they confirm the Kite licence and disclose royalty rates or pricing terms? If terms are non-public, that itself is a finding about "reasonable terms".
3. **The price side of the Xtandi case, from CMS:** query the CMS Part D / Part B spending-by-drug datasets for enzalutamide (and for tisagenlecleucel) to put a public-payer dollar figure on the "widely available" test.
