#!/usr/bin/env python3
"""Merge the per-lane findings.json files into the single evidence database.

  team-work/*/findings.json  ->  data/findings.json  +  data/findings.csv

Validates every finding object against the required keys and allowed
status/category/confidence values, renumbers duplicate finding ids, and reports
how many findings per team and per status. Stdlib only.

Usage: python3 scripts/aggregate_findings.py
"""
import csv
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEAM = os.path.join(ROOT, "team-work")

REQUIRED = ["finding_id", "topic", "claim", "source_url", "doi_or_nct",
            "publication_date", "sponsor", "financial_conflicts", "main_finding",
            "supporting_evidence", "contradicting_evidence", "independent_verification",
            "confidence", "status", "category"]
ALLOWED_STATUS = {"CONFIRMED", "SUPPORTED", "UNRESOLVED", "DISPROVEN"}
ALLOWED_CONF = {"HIGH", "MEDIUM", "LOW"}
ALLOWED_CAT = {"documented-misconduct", "conflict-of-interest", "poor-methodology",
               "failed-treatment", "commercial-decision", "deliberate-suppression",
               "unsupported-conspiracy", "structural-fact",
               # added during aggregation: a measured clinical effect is neither an
               # allegation nor a misconduct category, and lanes used these two names
               "treatment-effectiveness", "scientific-integrity"}
ALLOWED_TOPIC = {"pharmaceutical-economics", "clinical-trial-transparency",
                 "treatment-effectiveness", "scientific-integrity",
                 "unpublished-research", "public-funding"}


def main():
    paths = sorted(glob.glob(os.path.join(TEAM, "*", "findings.json")))
    findings, problems, seen = [], [], set()
    for p in paths:
        lane = os.path.basename(os.path.dirname(p))
        try:
            with open(p) as f:
                data = json.load(f)
        except Exception as e:  # noqa: BLE001
            problems.append("%s: cannot parse (%r)" % (lane, e))
            continue
        if isinstance(data, dict):  # tolerate {"findings": [...]}
            data = data.get("findings", [])
        for i, rec in enumerate(data, 1):
            if not isinstance(rec, dict):
                problems.append("%s[%d]: not an object" % (lane, i))
                continue
            rec = {k: (rec.get(k, "") if rec.get(k) is not None else "") for k in REQUIRED}
            rec["verified_by"] = rec.get("verified_by", "")
            rec["lane"] = lane
            fid = str(rec["finding_id"]).strip() or "%s-%03d" % (lane.split("-")[0].upper(), i)
            if fid in seen:
                fid = fid + "-" + lane.split("-")[0].upper()
            seen.add(fid)
            rec["finding_id"] = fid
            for k in ("status", "confidence", "category", "topic"):
                v = str(rec[k]).strip().upper() if k in ("status", "confidence") else str(rec[k]).strip()
                if k == "status" and v not in ALLOWED_STATUS:
                    problems.append("%s %s: bad status %r" % (fid, lane, v))
                if k == "confidence" and v not in ALLOWED_CONF:
                    problems.append("%s %s: bad confidence %r" % (fid, lane, v))
                if k == "category" and v not in ALLOWED_CAT:
                    problems.append("%s %s: bad category %r" % (fid, lane, v))
                if k == "topic" and v not in ALLOWED_TOPIC:
                    problems.append("%s %s: bad topic %r (normalising)" % (fid, lane, v))
                rec[k] = v
            if not str(rec["source_url"]).startswith("http"):
                problems.append("%s %s: no http source_url" % (fid, lane))
            findings.append(rec)

    out_json = os.path.join(ROOT, "data", "findings.json")
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w") as f:
        json.dump(findings, f, indent=2, ensure_ascii=False)
    cols = REQUIRED + ["verified_by", "lane"]
    with open(os.path.join(ROOT, "data", "findings.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for rec in findings:
            w.writerow(rec)

    from collections import Counter
    print("merged %d findings from %d lane files" % (len(findings), len(paths)))
    for k, v in Counter(x["status"] for x in findings).most_common():
        print("  status %-12s %d" % (k, v))
    for k, v in Counter(x["lane"] for x in findings).most_common():
        print("  lane   %-24s %d" % (k, v))
    for k, v in Counter(x["category"] for x in findings).most_common():
        print("  cat    %-24s %d" % (k, v))
    if problems:
        print("\nPROBLEMS (%d):" % len(problems))
        for p in problems:
            print("  -", p)
    print("\nwrote", out_json)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
