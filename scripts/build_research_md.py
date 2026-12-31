#!/usr/bin/env python3
"""Render research/<topic>.md and FINDINGS.md from data/findings.json.

Topic assignment is curated (a finding gets one primary home) because several lanes
tagged the same subject with different topic names.
"""
import json
import os
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = json.load(open(os.path.join(ROOT, "data", "findings.json")))
BY_ID = {f["finding_id"]: f for f in F}


def home(fid):
    if fid.startswith("A1-"):
        return "pharmaceutical-economics"
    if fid == "A2-LTR-002":
        return "pharmaceutical-economics"
    if fid.startswith("A2-"):
        return "scientific-integrity" if fid != "A2-LTR-008" else "clinical-trial-transparency"
    if fid.startswith("B1-"):
        return "unpublished-research" if fid in ("B1-LTR-006", "B1-LTR-008") else "clinical-trial-transparency"
    if fid == "B2-LTR-007":
        return "treatment-effectiveness"
    if fid.startswith("B2-"):
        return "clinical-trial-transparency"
    if fid.startswith("C1-"):
        return "treatment-effectiveness"
    if fid in ("C2-001", "C2-002", "C2-003", "C2-004", "C2-005", "C2-009", "C2-010"):
        return "pharmaceutical-economics"
    if fid in ("C2-006", "C2-007", "C2-008"):
        return "treatment-effectiveness"
    if fid in ("C3-LTR-003", "C3-LTR-004"):
        return "scientific-integrity"
    if fid.startswith("C3-"):
        return "treatment-effectiveness"
    if fid.startswith("D1-"):
        return "scientific-integrity"
    if fid in ("E1-LTR-002", "E1-LTR-003", "E1-LTR-004"):
        return "treatment-effectiveness"
    if fid == "E1-LTR-006":
        return "scientific-integrity"
    if fid in ("E1-LTR-010", "E1-LTR-011", "E1-LTR-012"):
        return "public-funding"
    if fid in ("E1-LTR-001", "E1-LTR-005", "E1-LTR-007", "E1-LTR-008", "E1-LTR-009"):
        return "unpublished-research"
    if fid.startswith("F1-"):
        return "public-funding"
    return "treatment-effectiveness"


INTRO = {
    "pharmaceutical-economics": """
## What the filings show

Revenue, R&D, patents and prices in cancer medicine are unusually well documented because
public companies must disclose them under securities law. Four facts carry this section.
Oncology is now a company's spine, not a side business: Keytruda alone was 45.9% of Merck's
FY2024 revenue and 48.7% of FY2025 (A1-PHARMA-001). The money does go back into research —
R&D was 28.0% of Merck's revenue and 23.1% of BMS's, and the "they buy back stock instead of
researching" claim does not survive the FY2024 filings, where BMS and Pfizer bought back no
shares (A1-PHARMA-002/003/004). What the money increasingly goes into is acquisition: Pfizer
paid $44.2bn for Seagen and booked $19.9bn of it as in-process R&D (A1-PHARMA-009).

The economic clock is exclusivity, not science. Merck dates Keytruda's US compound patent to
December 2028 (A1-PHARMA-005) and expects Medicare price negotiation to set a Keytruda price
from 1 January 2028 (A1-PHARMA-010); Revlimid's loss of exclusivity was a negotiated,
volume-capped licence arrival, not a cliff (A1-PHARMA-007). Because Keytruda is a biologic it
never appears in the Orange Book at all — the patent-thicket problem that is measurable for a
small molecule like Imbruvica (97–106 listed patents to 2033–2036) is structurally invisible for
the best-selling drug class in oncology (A1-PHARMA-005/006).

Price is the point of public friction, and the evidence is mixed rather than damning. Medicare
Part B spent $5.99bn on Keytruda in 2024 for 75,361 beneficiaries (A1-PHARMA-008); the median
monthly launch price of new cancer drugs rose about 2.5-fold in a decade with no association
between price and measured clinical benefit (C2-004). But the cost-of-development number that
is usually used to justify those prices is contested by a factor of fifty: peer-reviewed
estimates range from $113m to over $6bn per approved drug depending on method and discount rate
(C2-001/002/003), and the credibility of the large figure rests on firm-supplied, unpublished
cost data.

Nothing here is evidence of wrongdoing. It is evidence of a system in which the return on a
cancer drug is almost entirely a function of the length and breadth of its legal exclusivity.
""",
    "clinical-trial-transparency": """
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
""",
    "treatment-effectiveness": """
## What the trials actually show

Immunotherapy and targeted therapy produced real, large effects in some diseases and none in
others, and the distinction tracks the disease and the endpoint, not the marketing.

Large absolute gains: in advanced melanoma, 5-year overall survival of 52% with nivolumab plus
ipilimumab versus 26% with ipilimumab (nivolumab alone 44%; C1-LTR-001); in PD-L1-high advanced
lung cancer, 5-year survival 31.9% versus 16.3% (C1-LTR-002); in BRAF-mutant melanoma,
vemurafenib gave a 48% response rate versus 5% and an OS hazard ratio of 0.37 (C3-LTR-006); in
resected EGFR-mutated lung cancer, adjuvant osimertinib raised 5-year survival from 78% to 88%
(HR 0.49) after showing a very large disease-free survival benefit (C1-LTR-003); in refractory
large B-cell lymphoma, CD19 CAR-T produced 83% objective response (C1-LTR-004). Measured
against the historical chemotherapy era, these are the largest advances in the field — and they
apply to defined biomarker populations, not to "cancer".

Modest gains, and gains on the wrong endpoint: three separate bevacizumab trials in breast
cancer and glioblastoma doubled or extended progression-free survival with no overall-survival
benefit, and in two of them patient-reported quality of life or neurocognition was *worse*
(C1-LTR-006/007/008). Across 68 EMA indications approved 2009–2013, 35% had a survival gain at
approval with a median of 2.7 months, and after 5.4 years 49% still had no conclusive evidence
of survival or quality-of-life benefit (C1-LTR-011).

The denominator of benefit is small. Two 2018 label-based analyses estimated that about 4.90%
of US patients with advanced cancer would benefit from genome-targeted therapy and 12.46% from
checkpoint inhibitors (C1-LTR-009/010) — model estimates, not observed outcomes, and specific to
that year's approvals.

Where the field is weakest is translation. Oncology has the lowest probability of approval from
Phase I of any disease area: 5.1% in the industry dataset and 3.4% in an independent
406,038-trial analysis (C3-LTR-001/002). Amgen reproduced 6 of 53 landmark preclinical papers
(C3-LTR-003) and a pre-registered replication programme found replication effects a median 85%
smaller (C3-LTR-004). The newest modalities are earlier than their coverage suggests: the
leading mRNA cancer vaccine has one randomised phase 2b result that missed p<0.05
(C3-LTR-007), and no CAR-T has a randomised phase 3 result in a solid tumour (C3-LTR-009).
Chemotherapy, in the diseases where it is curative (testicular germ-cell tumours, Hodgkin
lymphoma, childhood ALL), still has the largest cure rates in oncology (C1-LTR-012).
""",
    "scientific-integrity": """
## What the integrity record shows

**No finding in this investigation meets the standard for "documented misconduct" except the
retraction and regulator records named below, and those records mostly do not allege intent.**
That is the honest headline. What is documented is narrower and more interesting.

Image duplication is measurable and not rare: 782 of 20,621 Western-blot papers (3.8%) in 40
journals contained at least one figure with inappropriate duplication, with journal rates from
0.3% to 12.4% (D1-FRAUD-001). No single "cancer biology" rate was reported by that study, and
duplication has innocent causes — the paper's authors say so.

The best-documented recent case is Dana-Farber, January 2024: 6 retraction requests and 31
corrections across four researchers, 16 papers still under review, three cleared (D1-FRAUD-002).
The notices themselves describe figure-assembly errors and image reuse, not fabrication, and one
notice records an author disagreeing (D1-FRAUD-003). The most-documented older case is Potti:
ORI found research misconduct on 9 November 2015 in nine papers; the $112.5m Duke False Claims
Act settlement of March 2019 is a *different* matter and does not name him (D1-FRAUD-004/005).
Mass retraction exists and was mostly a peer-review fraud, not a data fraud: Tumor Biology's
2017 notice lists 107 retracted papers (D1-FRAUD-006). Retraction is not proof of fraud — in a
survey of 571 retracted cancer papers, fraud was the stated reason in 28.4% and error in 24.2%
(D1-FRAUD-010).

Conflicts of interest are pervasive and documented; their effect on conclusions is real but
modest and mechanical. The Cochrane review of 75 papers found industry-sponsored studies more
often report sponsor-favourable results (RR 1.27) and conclusions (RR 1.34) (A2-LTR-001).
15,585 US medical oncologists received $509m in industry payments over 2014–2019
(A2-LTR-002); 46.4% of NCCN guideline panelists reported at least one financial conflict
(A2-LTR-006); disclosure on journal forms was complete for only 39.5% of publications checked
against payment records (A2-LTR-005). The counterweight: conflicts among FDA advisory committee
voting members fell from 40% to 0% and were not associated with votes (A2-LTR-007). A conflict
is a fact about a relationship; it is not a finding about a result.
""",
    "unpublished-research": """
## Suppression, abandonment, and the claims that do not survive

**No case in this investigation meets the standard for deliberate suppression**: a primary
record showing intentional withholding of a useful result. What exists is a documented
publication gap (see `clinical-trial-transparency.md`), a set of commercial and scientific
decisions that ended promising programmes, and four well-known "suppressed cure" narratives
that the record contradicts.

Overlooked-but-real: aspirin in Lynch syndrome (CAPP2, n=861). Two years of aspirin cut
colorectal cancer incidence over 10 years, ITT HR 0.65, publicly and charitably funded, with only
7 registered aspirin/Lynch trials and no industry sponsor (E1-LTR-001, C2-007). The reason is
economic structure — nobody can price a 1970s generic — not concealment.

Promising phase 2 that failed in phase 3: selumetinib in uveal melanoma (PFS HR 0.46 → 0.78),
bevacizumab in glioblastoma (PFS gain, OS HR 0.88), nivolumab in recurrent glioblastoma
(OS HR 1.04). These are failed treatments, not suppressed ones (E1-LTR-002/003/004).

The "suppressed cure" claims fail against their own records. Burzynski's antineoplastons: no
randomised evidence, NCI's own phase II enrolled 9 patients with none of 6 assessable
responding, the sole registered phase 3 was withdrawn by the sponsor, and the FDA's 2013
Warning Letter found misclassified tumour responses in 9 of 27 subjects (E1-LTR-005/006); a
Texas appeals court reinstated a licence suspension and 10 years' probation (E1-LTR-007).
Laetrile: a 178-patient randomised trial showed no benefit and cyanide toxicity, and the
Supreme Court unanimously rejected a right of access (E1-LTR-008). DCA: only phase I/II studies
and no phase III (E1-LTR-009).
""",
    "public-funding": """
## Public money, private capture, and the affordability question

NCI's enacted appropriation was $7.224bn in FY2025 and $7.352bn in FY2026 — 14.9% and 15.0% of
the NIH total (15.4%/15.5% excluding ARPA-H) (F1-PUB-001). Industry oncology R&D is estimated at
more than $80bn a year, roughly 11:1 against the NCI budget (F1-PUB-002). The public purse is
therefore the smaller partner in money, but not obviously in origin: the much-cited analysis of
210 new molecular entities approved 2010–2016 found NIH-linked publications associated with
every one of them (F1-PUB-003) — a claim its own authors qualify as being about *drug targets*,
not the drugs, and one that over-attributes whole projects if read as "NIH discovered the drug"
(F1-PUB-004).

Public-to-private transfer is documented in specific cases: the NIH granted Kite an exclusive
licence to a government-owned CD19 CAR patent family from the NCI surgery branch (F1-PUB-005),
and the resulting product, tisagenlecleucel, was priced at $475,000 (F1-PUB-008, SUPPORTED —
the price is from a Health Affairs commentary). Bayh-Dole's practical leverage is empirically
narrow: NIH-derived patents were cited as protecting exclusivity for 34 of 313 drugs, about 0.6%
of the NIH project cost behind them (F1-PUB-007). March-in was refused for Xtandi by NIH on
21 March 2023 and on appeal by HHS on 5 February 2024; the agency said the drug is "widely
available to the public on the market" (F1-PUB-006).

Funding shocks have documented effects on the researcher, not just the accountant: the 2013
sequestration cut NIH by about 5% ($1.55bn) and funded roughly 700 fewer grants, with NCI
project counts falling (E1-LTR-010); at least one registered cancer trial was terminated
explicitly for lack of funding with its phase II portion never conducted (E1-LTR-011).
""",
}

DETAIL_ORDER = ["claim", "main_finding", "supporting_evidence", "contradicting_evidence",
                "independent_verification"]


def block(f):
    out = ["", "### %s — %s / %s" % (f["finding_id"], f["status"], f["confidence"]), "",
           "*Claim:* %s" % f["claim"], "",
           "*What the record shows:* %s" % (f["main_finding"] or ""), "",
           "*Supporting evidence:* %s" % (f["supporting_evidence"] or ""), "",
           "*Contradicting evidence or limit:* %s" % (f["contradicting_evidence"] or "none identified"), "",
           "*Independent verification:* %s" % (f["independent_verification"] or "single source only"), ""]
    extra = []
    if f.get("sponsor"):
        extra.append("Sponsor/funder: %s" % f["sponsor"])
    if f.get("financial_conflicts"):
        extra.append("Financial interests: %s" % f["financial_conflicts"])
    if f.get("doi_or_nct"):
        extra.append("DOI / NCT: %s" % f["doi_or_nct"])
    if f.get("publication_date"):
        extra.append("Date: %s" % f["publication_date"])
    if extra:
        out.append("*" + "; ".join(extra) + "*")
    out += ["", "*Primary source:* <%s>" % f["source_url"], "",
            "*Category:* %s%s" % (f["category"], ("; lane " + f["lane"]) if f.get("lane") else "")]
    return "\n".join(out) + "\n"


def main():
    groups = OrderedDict((t, []) for t in INTRO)
    for f in F:
        groups[home(f["finding_id"])].append(f)
    for t, fs in groups.items():
        fs.sort(key=lambda x: ({"CONFIRMED": 0, "SUPPORTED": 1, "UNRESOLVED": 2, "DISPROVEN": 3}[x["status"]], x["finding_id"]))
        c = Counter(x["status"] for x in fs)
        out = ["# %s" % t.replace("-", " ").title(), "",
               "*Part of the cancer-research-transparency investigation. Every claim carries a finding id "
               "(`data/findings.csv`) and a primary source URL. Status: CONFIRMED = primary record plus "
               "independent corroboration; SUPPORTED = one primary record or multiple credible secondary "
               "sources; UNRESOLVED; DISPROVEN. Confidence is about the finding, not the allegation.*", "",
               "**Findings in this file: %d — %s**" % (len(fs), ", ".join("%s %d" % kv for kv in c.items())), "",
               INTRO[t].strip(), "",
               "## Findings", "",
               "| ID | Status | Conf. | Claim | Primary source |", "|----|--------|-------|-------|----------------|"]
        for f in fs:
            out.append("| %s | %s | %s | %s | %s |" % (
                f["finding_id"], f["status"], f["confidence"],
                f["claim"].replace("|", "/")[:220], f["source_url"]))
        out += ["", "## Detail", ""]
        for f in fs:
            out.append(block(f))
        out += ["", "## What would change these conclusions", "",
                "Each finding names its contradicting evidence above. The three that would move most "
                "if new records appeared: the registry non-reporting share (a re-definition of "
                "applicability), the sponsorship-bias effect size (a large null re-analysis), and the "
                "suppression question (a primary record of deliberate withholding has not been found).", ""]
        with open(os.path.join(ROOT, "research", t + ".md"), "w") as fh:
            fh.write("\n".join(out))
        print("wrote research/%s.md (%d findings)" % (t, len(fs)))

    # FINDINGS.md — full index grouped by status
    out = ["# Findings index", "",
           "%d findings across six topics. `data/findings.csv` is the machine-readable version; "
           "`data/findings.json` is the same with full text. Source ids (e.g. `A1-S3`) are defined in "
           "`SOURCES.md`; primary source URLs are in each row below." % len(F), ""]
    for status in ["CONFIRMED", "SUPPORTED", "UNRESOLVED", "DISPROVEN"]:
        fs = [f for f in F if f["status"] == status]
        out += ["## %s (%d)" % (status, len(fs)), "",
                "| ID | Topic | Conf. | Claim | Source |", "|----|-------|-------|-------|--------|"]
        for f in fs:
            out.append("| %s | %s | %s | %s | <%s> |" % (
                f["finding_id"], home(f["finding_id"]), f["confidence"],
                f["claim"].replace("|", "/")[:240], f["source_url"]))
        out.append("")
    with open(os.path.join(ROOT, "FINDINGS.md"), "w") as fh:
        fh.write("\n".join(out))
    print("wrote FINDINGS.md")


if __name__ == "__main__":
    main()
