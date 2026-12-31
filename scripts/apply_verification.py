#!/usr/bin/env python3
"""Apply Team G (wave 2) verification verdicts to the lane findings files.

- Adds an explicit `verification` marker to `independent_verification`.
- Replaces the `claim` of every claim that a verifier marked PARTIALLY-VERIFIED with
  the verifier's corrected wording, and appends the correction to
  `contradicting_evidence` so the original error is not hidden.
- Writes team-work/verification_map.json (claim -> finding ids) if missing.

Run once, then re-run scripts/aggregate_findings.py.
"""
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEAM = os.path.join(ROOT, "team-work")

MAP = {
    "V1": ["B1-LTR-001"], "V2": ["B1-LTR-003"], "V3": ["B1-LTR-005"],
    "V4": ["B2-LTR-003"], "V5": ["B2-LTR-008"],
    "V6": ["A1-PHARMA-001"], "V7": ["A1-PHARMA-005"], "V8": ["A1-PHARMA-008"],
    "V9": ["F1-PUB-001"],
    "V10": ["C2-001", "C2-002"], "V11": ["F1-PUB-003"], "V12": ["F1-PUB-006"],
    "V14": ["C2-004"],
    "V15": ["A2-LTR-001"], "V16": ["D1-FRAUD-002"],
    "V17": ["D1-FRAUD-004", "D1-FRAUD-005"], "V18": ["D1-FRAUD-001"],
    "V19": ["A2-LTR-002"],
    "V20": ["E1-LTR-001", "C2-007"], "V21": ["C1-LTR-011", "C2-006"],
    "V22": ["C1-LTR-009", "C1-LTR-010", "C3-LTR-005"],
    "V23": ["C1-LTR-001"], "V24": ["C1-LTR-003"], "V25": ["C1-LTR-007"],
}

# corrected claim text used where the verifier marked PARTIALLY-VERIFIED
CORRECTIONS = {
    "B1-LTR-003": "Among 3,651 completed results-posted cancer trials with day-precision dates, the median gap from primary completion to results first posted was 538 days and 11.0% posted within 365 days; across all 4,466 results-posted trials the median was about 555 days (11.3% within 365 days). [Corrected after G1 verification: the 538-day figure holds for the day-precision subset only.]",
    "C2-001": "DiMasi, Grabowski & Hansen (2016) reported a mean capitalised pre-approval cost of $2,558m (2013 dollars) for 106 drugs from 10 firms, made up of a mean out-of-pocket cost of $1,395m plus a mean time (capital) cost of $1,163m. [Corrected after G3 verification: an earlier draft called $1,163m a median out-of-pocket figure; it is the mean time cost.]",
    "C2-002": "Wouters, McKee & Luyten (JAMA 2020, corrected 2022) estimated a median capitalised R&D investment of $1,141.7m (2018 dollars) using public records for 63 of 355 approvals, with antineoplastic and immunomodulating agents highest at $2,771.6m (n=20); the original $985.3m figure was superseded by the September 2022 correction. [Corrected after G3 verification.]",
    "F1-PUB-003": "Galkina Cleary et al. (PNAS 2018) found NIH funding supported at least one publication linked to each of the 210 new molecular entities approved 2010-2016, representing more than $100bn in linked project costs (about 20% of the NIH budget over 2000-2016), and stated that the funding was 'focused primarily on the drug targets rather than on the NMEs themselves'. Conti & David (F1000Research 2020) contest the 'pay twice' policy argument rather than the method itself. [Corrected after G3 verification.]",
    "C1-LTR-009": "Two 2018 cross-sectional FDA-label analyses estimated that, of all US patients with advanced cancer in 2018, 4.90% would benefit from genome-targeted therapy (8.33% eligible; Marquart, Chen & Prasad, JAMA Oncology 2018) and 12.46% would respond to checkpoint inhibitors (43.63% eligible; Haslam & Prasad, JAMA Network Open 2019). Both are model-based estimates from label response rates, not observed outcomes. [Attribution corrected after G5 verification.]",
    "C1-LTR-010": "Of all US patients with advanced cancer in 2018, 43.63% were estimated eligible for checkpoint inhibitors and 12.46% estimated to respond (Haslam & Prasad, JAMA Network Open 2019) - a model-based estimate from label response rates, specific to the 2018 approval landscape. [Corrected after G5 verification.]",
    "C3-LTR-005": "In 2018, 8.33% of US patients with advanced cancer were eligible for genome-targeted therapy and 4.90% were estimated to benefit (Marquart, Chen & Prasad, JAMA Oncology 2018); under the broader checkpoint-inhibitor definition, 43.63% were eligible and 12.46% estimated to respond (Haslam & Prasad, JAMA Network Open 2019). These are model-based estimates, not observed outcomes. [Attribution corrected after G5 verification.]",
    "C1-LTR-001": "In the three-arm CheckMate 067 trial (n=945, previously untreated advanced melanoma), 5-year overall survival was 52% with first-line nivolumab plus ipilimumab, 44% with nivolumab alone and 26% with ipilimumab alone. [Third arm added after G5 verification.]",
    "C1-LTR-003": "Adjuvant osimertinib in resected stage IB-IIIA EGFR-mutated NSCLC improved 24-month disease-free survival from 52% to 89% overall (HR 0.20; primary endpoint stage II-IIIA 44% to 90%, HR 0.17) and 5-year overall survival from 78% to 88% overall (HR 0.49; stage II-IIIA 73% to 85%). [Scope note added after G5 verification.]",
}


def main():
    with open(os.path.join(TEAM, "verification_map.json"), "w") as f:
        json.dump(MAP, f, indent=2)

    verdicts = {}
    for p in sorted(glob.glob(os.path.join(TEAM, "G*-verify", "verification.json"))):
        lane = os.path.basename(os.path.dirname(p))
        for r in json.load(open(p)):
            verdicts[r["claim_id"]] = (lane, r)

    by_finding = {}
    for claim_id, fids in MAP.items():
        for fid in fids:
            by_finding[fid] = claim_id

    touched = 0
    for p in sorted(glob.glob(os.path.join(TEAM, "*", "findings.json"))):
        lane = os.path.basename(os.path.dirname(p))
        if lane.startswith("G"):
            continue
        data = json.load(open(p))
        changed = False
        for rec in data:
            fid = rec.get("finding_id")
            if fid not in by_finding:
                continue
            cid = by_finding[fid]
            glane, v = verdicts.get(cid, (None, None))
            if not v:
                continue
            marker = "Independent verification (%s, %s): %s (confidence %s). %s" % (
                glane, cid, v.get("verdict"), v.get("confidence"),
                (v.get("record_says") or "")[:400])
            rec["independent_verification"] = marker
            rec["verified_by"] = "%s %s %s" % (glane, cid, v.get("verdict"))
            if v.get("verdict") == "PARTIALLY-VERIFIED" and fid in CORRECTIONS:
                rec["claim"] = CORRECTIONS[fid]
                rec["contradicting_evidence"] = (
                    (rec.get("contradicting_evidence") or "") +
                    " [Verifier correction (%s): %s]" % (cid, (v.get("problem_with_claim") or "")[:300]))
            changed = True
            touched += 1
        if changed:
            json.dump(data, open(p, "w"), indent=2, ensure_ascii=False)
    print("applied verification to %d findings (%d verdicts loaded)" % (touched, len(verdicts)))


if __name__ == "__main__":
    main()
