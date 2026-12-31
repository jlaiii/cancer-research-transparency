#!/usr/bin/env python3
"""Consolidate every lane's sources.md into one SOURCES.md and metadata.json.

Lane-local ids (S1..Sn) are kept but prefixed with the lane code, e.g. A1-S3, so
the report can cite any source unambiguously. Rows are deduplicated by URL across
lanes (first occurrence wins; later ones are recorded as aliases).
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEAM = os.path.join(ROOT, "team-work")
ORDER = ["A1-pharma-economics", "A2-conflicts", "B1-trial-reporting", "B2-outcome-switching",
         "C1-effectiveness", "C2-cost", "C3-emerging", "D1-fraud", "E1-suppression",
         "F1-public-funding", "G1-verify", "G2-verify", "G3-verify", "G4-verify", "G5-verify"]
TITLES = {
    "A1-pharma-economics": "Team A1 — pharmaceutical economics",
    "A2-conflicts": "Team A2 — conflicts of interest",
    "B1-trial-reporting": "Team B1 — trial results reporting",
    "B2-outcome-switching": "Team B2 — selective reporting and endpoints",
    "C1-effectiveness": "Team C1 — treatment effectiveness",
    "C2-cost": "Team C2 — cost of development, pricing, cost-effectiveness",
    "C3-emerging": "Team C3 — emerging treatments and translation",
    "D1-fraud": "Team D1 — scientific integrity",
    "E1-suppression": "Team E1 — suppression, abandonment, overlooked research",
    "F1-public-funding": "Team F1 — public funding and commercialisation",
    "G1-verify": "Team G1 — verification (trial transparency)",
    "G2-verify": "Team G2 — verification (company economics, NCI appropriations)",
    "G3-verify": "Team G3 — verification (cost, price, taxpayer contribution, march-in)",
    "G4-verify": "Team G4 — verification (integrity, conflicts)",
    "G5-verify": "Team G5 — verification (treatment effects)",
}
ROW = re.compile(r"^\|\s*([A-Z]?\d+[a-z]?)\s*\|(.+)$")


def parse_sources_md(path):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path) as f:
        for line in f:
            m = ROW.match(line.strip())
            if not m:
                continue
            cells = [c.strip() for c in m.group(2).split("|")]
            if len(cells) < 6:
                continue
            url, publisher, date, evidence, accessed, status = cells[:6]
            if url.lower().startswith("http") is False and "http" not in url:
                continue
            rows.append({"local_id": m.group(1), "url": url, "publisher": publisher,
                         "date": date, "evidence": evidence, "accessed": accessed,
                         "status": status})
    return rows


def main():
    out = ["# Source index", "",
           "Every source cited in `report.md`, `FINDINGS.md` and `research/*.md`, consolidated from",
           "the lane source indexes in `team-work/*/sources.md`. Ids are lane-prefixed (`A1-S3` =",
           "lane A1, source 3). `Accessed` is 2026-12-31 for every row unless stated.",
           "Status: `verified` = fetched and read; `partial` = abstract/metadata only, or full text",
           "blocked; `blocked` = could not fetch (recorded as a limitation).", ""]
    all_rows, by_url, meta = [], {}, []
    for lane in ORDER:
        rows = parse_sources_md(os.path.join(TEAM, lane, "sources.md"))
        if not rows:
            continue
        code = lane.split("-")[0]
        out += ["## %s" % TITLES.get(lane, lane), "",
                "| ID | URL | Publisher | Date | What it evidences | Accessed | Status |",
                "|----|-----|-----------|------|-------------------|----------|--------|"]
        for r in rows:
            gid = "%s-%s" % (code, r["local_id"])
            dup = by_url.get(r["url"])
            if dup:
                r["global_id"] = dup
                r["alias_of"] = dup
            else:
                r["global_id"] = gid
                by_url[r["url"]] = gid
                all_rows.append(r)
            r["lane"] = lane
            meta.append({"id": r["global_id"], "local_id": r["local_id"], "lane": lane,
                         "url": r["url"], "publisher": r["publisher"], "date": r["date"],
                         "evidence": r["evidence"], "accessed": r["accessed"],
                         "status": r["status"]})
            out.append("| %s | %s | %s | %s | %s | %s | %s |" % (
                gid, r["url"], r["publisher"], r["date"], r["evidence"],
                r["accessed"] or "2026-12-31", r["status"]))
        out.append("")

    findings = json.load(open(os.path.join(ROOT, "data", "findings.json")))
    from collections import Counter
    stats = {
        "generated": "2026-12-31",
        "sources_total": len(all_rows),
        "sources_by_lane": dict(Counter(x["lane"] for x in meta)),
        "sources_by_status": dict(Counter(x["status"].split()[0].lower() for x in meta)),
        "findings_total": len(findings),
        "findings_by_status": dict(Counter(f["status"] for f in findings)),
        "findings_by_category": dict(Counter(f["category"] for f in findings)),
        "findings_by_topic": dict(Counter(f["topic"] for f in findings)),
    }
    out += ["## Summary", "",
            "- Unique sources: **%d** (%d rows including duplicates across lanes)" % (
                len(all_rows), len(meta)),
            "- Findings: **%d**" % len(findings),
            "- By status: " + ", ".join("%s %d" % kv for kv in stats["findings_by_status"].items()),
            ""]
    with open(os.path.join(ROOT, "SOURCES.md"), "w") as f:
        f.write("\n".join(out))
    md = {"stats": stats, "sources": meta, "findings": findings}
    with open(os.path.join(ROOT, "metadata.json"), "w") as f:
        json.dump(md, f, indent=2, ensure_ascii=False)
    print("sources unique=%d rows=%d; findings=%d" % (len(all_rows), len(meta), len(findings)))
    print(json.dumps(stats, indent=1)[:900])
    return 0


if __name__ == "__main__":
    sys.exit(main())
