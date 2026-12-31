#!/usr/bin/env python3
"""Emit reports/findings.json (the register the front-page generator reads) from data/findings.json.

Adds plain_title / plain_meaning for the headline findings (curated below); other findings
fall back to their formal claim, which the generator accepts.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = json.load(open(os.path.join(ROOT, "data", "findings.json")))

SECTION = {
    "pharmaceutical-economics": "PE", "clinical-trial-transparency": "CTT",
    "treatment-effectiveness": "TE", "scientific-integrity": "SI",
    "unpublished-research": "UR", "public-funding": "PF",
}
import importlib.util
spec = importlib.util.spec_from_file_location("brm", os.path.join(ROOT, "scripts", "build_research_md.py"))
brm = importlib.util.module_from_spec(spec); spec.loader.exec_module(brm)

PLAIN = {
 "B1-LTR-001": ("Two-thirds of completed cancer trials have no results posted",
   "8,620 of 13,086 completed trials registered on ClinicalTrials.gov had no results section years after finishing. Exempt trials are included, so this is what the registry holds, not a legal count of violations."),
 "B1-LTR-003": ("When results are posted, it takes about 1.5 years",
   "Median 538 days from completion to results on day-precision dates; only 11% met the one-year deadline."),
 "B1-LTR-004": ("Academia posts results less often than industry",
   "Industry 50.0% of completed trials, universities 26.5%, NIH 75.7% - so under-reporting is not an industry-only problem."),
 "B1-LTR-005": ("The FDA has issued 11 non-compliance notices in the programme's whole history",
   "And no civil penalty is publicly documented, though the law allows one."),
 "B2-LTR-003": ("One in five phase 3 cancer trials changed its main endpoint, usually silently",
   "19.2% of 755 trials had a detectable primary-endpoint change; 70.3% of those were not disclosed in the paper."),
 "B2-LTR-008": ("Avastin's breast-cancer approval was withdrawn after PFS gains failed to become survival gains",
   "FDA decision effective 18 November 2011 after the confirmatory trials showed no overall-survival benefit."),
 "B2-LTR-004": ("Industry trials do NOT switch endpoints more - the suspicion was tested and failed",
   "In the one cohort that measured it, for-profit funding was associated with LOWER odds of switching (OR 0.22)."),
 "A2-LTR-001": ("Industry-funded studies report favourable results a bit more often",
   "Cochrane review of 75 papers: RR 1.27 for favourable results, 1.34 for favourable conclusions; no difference on most bias domains."),
 "A2-LTR-003": ("A senior cancer doctor resigned over undisclosed payments",
   "MSK's chief medical officer received ~$3.5m from nine companies and did not disclose in ~60% of his papers; resigned 13 Sep 2018."),
 "A1-PHARMA-001": ("One drug is half of Merck's revenue",
   "Keytruda was 45.9% of Merck's FY2024 revenue and 48.7% of FY2025, straight from the 10-K."),
 "A1-PHARMA-004": ("'They buy back stock instead of researching' - not true in FY2024",
   "BMS and Pfizer repurchased no shares; Merck's R&D was 13.7x its buybacks."),
 "A1-PHARMA-005": ("Keytruda's US patent runs to December 2028 (family patents to 2029)",
   "And because it is a biologic it never appears in the Orange Book at all."),
 "A1-PHARMA-008": ("Medicare Part B spent $5.99bn on Keytruda in one year",
   "75,361 beneficiaries, 2024, average sales price $56.98 per mg."),
 "C2-002": ("What a drug costs to develop is contested 50-fold",
   "Peer-reviewed estimates run from $113m to over $6bn per approved drug; the firm-survey figure is $2.6bn mean, the public-record median is $1.14bn."),
 "C2-004": ("Cancer drug launch prices rose 2.5-fold with no relation to benefit",
   "$5,790 to $14,580 per month (2009-10 to 2018-19); no association with clinical benefit across 47 drugs."),
 "A2-LTR-002": ("15,585 cancer doctors received $509m from industry in six years",
   "2014-2019 Open Payments analysis; in 2018, 1% of oncologists got 37% of the money."),
 "D1-FRAUD-001": ("About 4% of Western-blot papers contain a duplicated image",
   "782 of 20,621 papers; some duplication is innocent, and the study reports no single cancer-wide rate."),
 "D1-FRAUD-002": ("Dana-Farber asked for 6 retractions and 31 corrections in January 2024",
   "Across four researchers; 16 papers under review, 3 cleared. The notices describe assembly errors, not fabrication."),
 "D1-FRAUD-010": ("Retraction is not proof of fraud",
   "In 571 retracted cancer papers fraud was the stated reason 28.4% of the time and error 24.2%."),
 "C1-LTR-001": ("Immunotherapy doubled 5-year survival in advanced melanoma",
   "52% with nivolumab plus ipilimumab vs 26% with ipilimumab (nivolumab alone 44%), n=945."),
 "C1-LTR-003": ("Adjuvant osimertinib moved 5-year survival from 78% to 88% in resected lung cancer",
   "After a disease-free survival result (52% to 89% at 24 months, HR 0.20) in EGFR-mutated stage IB-IIIA."),
 "C1-LTR-006": ("Avastin doubled progression-free survival in breast cancer - and survival did not move",
   "11.8 vs 5.9 months PFS, OS 26.7 vs 25.2 months (HR 0.88, P=0.16), no quality-of-life gain."),
 "C1-LTR-007": ("In glioblastoma, Avastin slowed progression and possibly made survival worse",
   "PFS 10.7 vs 7.3 months (HR 0.79); OS 15.7 vs 16.1 (HR 1.13); patient-reported quality of life worse."),
 "C1-LTR-011": ("Only a third of approved cancer drugs had a survival gain at approval",
   "24 of 68 EMA indications 2009-13; median gain 2.7 months; 49% still uncertain after 5.4 years."),
 "C3-LTR-001": ("Nine in ten cancer drug programmes that enter phase 1 never reach approval",
   "Phase I to approval: 5.1% (industry data) and 3.4% (independent 406,038-trial analysis)."),
 "C3-LTR-007": ("The headline mRNA cancer vaccine has one randomised trial - and it missed p<0.05",
   "RFS HR 0.561, p=0.053, n=157; phase 3 runs to 2029."),
 "E1-LTR-001": ("A cheap generic cuts colorectal cancer in Lynch syndrome - and nobody markets it",
   "CAPP2: 861 randomised, HR 0.65 over 10 years, publicly and charitably funded, no industry sponsor."),
 "E1-LTR-005": ("The 'suppressed cure' (antineoplastons) fails its own records",
   "No randomised evidence; NCI's phase II had 9 patients and none of 6 assessable responded; the sponsor withdrew its own phase 3."),
 "F1-PUB-001": ("NCI's budget is $7.35bn - about a fifteenth of the NIH total",
   "FY2026: $7.352bn of $48.993bn (15.0%); FY2025 $7.224bn (14.9%), a carried-forward level."),
 "F1-PUB-006": ("The government refused to force a lower price on a taxpayer-funded cancer drug",
   "March-in on Xtandi denied by NIH in March 2023 and on appeal by HHS in February 2024."),
 "F1-PUB-007": ("Bayh-Dole's patent lever is tiny in practice",
   "NIH-derived patents protected exclusivity for 34 of 313 drugs - 0.59% of the NIH project cost behind them."),
}

items = []
for f in F:
    fid = f["finding_id"]
    item = {
        "id": fid,
        "team": f.get("lane", ""),
        "section": SECTION[brm.home(fid)],
        "title": f["claim"],
        "description": f["main_finding"] or f["claim"],
        "status": f["status"],
        "confidence": f["confidence"],
        "source_url": f["source_url"],
        "doi_or_identifier": f.get("doi_or_nct", ""),
        "publication_date": f.get("publication_date", ""),
        "category": f.get("category", ""),
        "date_investigated": "2026-12-31",
        "alternative_explanations": [f.get("contradicting_evidence") or "none identified"],
        "verified_by": f.get("verified_by", ""),
        "reproduction": "data/findings.csv row %s; research/ files; scripts/aggregate_findings.py" % fid,
    }
    if fid in PLAIN:
        item["plain_title"], item["plain_meaning"] = PLAIN[fid]
    items.append(item)

out = {"generated": "2026-12-31", "count": len(items),
       "note": "Register of record. Rendered to data/findings.csv by scripts/aggregate_findings.py; "
               "plain_title/plain_meaning are curated for the headline findings.",
       "findings": items}
with open(os.path.join(ROOT, "reports", "findings.json"), "w") as fh:
    json.dump(out, fh, indent=2, ensure_ascii=False)
print("reports/findings.json:", len(items), "findings;", sum(1 for i in items if "plain_title" in i), "with plain titles")
