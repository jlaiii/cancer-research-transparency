# Lane C2 — notes, dead ends, gaps, next questions

## Dead ends and blocked fetches

- **Light & Warburton full PDF blocked.** `https://link.springer.com/content/pdf/10.1057/biosoc.2010.40.pdf` returned an HTML challenge page (pdftotext reported "May not be a PDF file"), so their headline estimate could not be read from the paper itself. What is verified: the abstract (via Springer HTML) and note 1 of the article, which states the 5%-discount recalculation figures used in the report ($275.2m mean / $203.7m median per self-originated NCE). Two secondary sources disagree on their headline number ($43.4m vs $59.4m "new estimate"); **neither was adopted** and neither appears in the report. Treat any "Light and Warburton say $43.4 million" claim as unverified until the paper is read directly.
- **`link.springer.com` article for PharmacoEconomics 2023** (launch/post-launch prices of injectable cancer drugs, DOI 10.1007/s40273-023-01320-4) returned a near-empty body to the extractor; the intended backup launch-price series is therefore unused. Not needed, since Vokinger 2021 + ICER 2025 both verified.
- **SAGE/PMC PDF for Rennane 2021** would not download (`pdftotext` produced no text); the HTML version of PMC8855407 was used instead and the conclusions + Table 2 text were captured.
- **Fojo 2014 numbers not retrievable.** The abstract is qualitative; the per-drug month figures (commonly quoted as a median survival gain of ~2 months for 71 FDA approvals) were **not** verified and are deliberately excluded. Anything citing them should fetch the full text first.
- **Rupp & Zuckerman 2017** is a research letter; the PubMed record carries no abstract text, so no numbers could be confirmed.
- **Gyawali 2019 (JAMA Intern Med, accelerated approval clinical benefit)** could not be located through E-utilities by DOI or author+title queries (5 attempts, 0 hits). Its commonly quoted figures are therefore not used.
- **FDA notice for the atezolizumab withdrawal** (as opposed to Roche's release) was not fetched. The finding is left at SUPPORTED/MEDIUM for that reason.
- **Wouters 2020 has two published corrections** (JAMA 2022;328(11):1110 and 328(11):1111; DOIs 10.1001/jama.2022.14317 and 10.1001/jama.2022.14733). Their content was not checked. This is a loose end worth closing before the $985.3m / $2,771.6m figures are quoted as final — the corrections are the kind that could touch a table value.
- One extraction slip: the OS confidence-interval upper bound in the Hey et al. JNCI abstract was cut off in the fetch (HR 0.90, CI starting at 0.80). The report quotes only the point estimate and the PFS CI.

## What I could not verify (and would want before publication)

1. **An FDA-specific analysis with a median overall-survival gain and a DOI.** Davis 2017 is EMA (2009-13). The task asked for FDA approvals specifically. Candidates to chase: Gyawali/Hey/Kesselheim JAMA Intern Med 2019; Salas-Vega JAMA Oncol 2017; and more recent FDA-cohort analyses. This is the biggest gap in the lane.
2. A second, independent cost-per-QALY computation for imetelstat or ciltacabtagene autoleucel — the ICER benchmarks are one institution's own model.
3. Whether the Wouters 2022 corrections alter the $985.3m median or the $2,771.6m oncology median.
4. Whether any of the 9 dichloroacetate registry entries carries a commercial collaborator under a different field (I only checked `leadSponsor.class`).
5. Real (net) US prices paid for the named drugs — ICER's net price is a modelled best estimate, not an audited transaction price.

## Analytic cautions recorded for the parent

- **Do not repeat the "90% of development cost is capitalised opportunity cost" line.** Verified arithmetic: DiMasi 2016's capitalised top-up is $1,163m of $2,558m = **45%**. In the earlier $802m paper the split was about half. If someone wants a "most of the cost is time, not cash" claim, the honest number is ~45–50%.
- Roughly a 50-fold range across published estimates ($113m to >$6bn) means the cost of development cannot be used to adjudicate whether a given price is justified — in either direction.
- The DiMasi estimate is a **mean** from a confidential survey of 10 unnamed firms; Wouters is a **median** from public filings covering 18% of approvals. They are not directly comparable; comparing them as "the two estimates of the same quantity" is a category error that both camps make.
- Price is not evidence of misconduct. The two "commercial decision" findings (bevacizumab, atezolizumab) are documented regulatory events in which a sponsor pursued an endpoint that could support an approval; the FDA record contains no finding of fraud, and none is implied.
- ICER's $100k–$150k per QALY/evLY thresholds are a private convention. Framing "68–73% discount needed" as a fact about what a drug is "worth" overstates the authority of the benchmark.

## Next three questions

1. Does the FDA-specific literature (post-2015, with OS and QoL follow-up) reproduce Davis's 35%/2.7-month result, or is the EMA cohort unrepresentative? Needed to answer "how many FDA-approved cancer drugs showed an OS gain".
2. What happened to the CAPP2 result translationally — was there ever a regulatory filing, guideline change or purchaser decision for aspirin in Lynch syndrome, and did any of it turn on cost? That is the cleanest test of whether cheap-prevention evidence is acted on.
3. Where the ICER HBPB shortfalls are largest (e.g. imetelstat, 68–73%), was the price set with reference to the benchmark or to comparator prices — and is there any documented correspondence (payer negotiation records, company statements) linking cost-effectiveness assessment to the launch price? This is the only path from "price vs value gap" to a documented commercial decision.
