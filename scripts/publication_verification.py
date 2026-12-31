#!/usr/bin/env python3
"""Verify each DOI in data/publications.csv against Crossref, OpenAlex and PubMed.

For each row it records: whether the DOI resolves, title, journal, year, citation
count, whether OpenAlex flags it retracted, and any Crossref retraction/correction
relation (update-to / updated-by). Writes data/publications_checked.json and a
summary table. Stdlib only.

Usage: python3 scripts/publication_verification.py [--offline]
"""
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
CACHE = os.path.join(DATA, "doi_cache")
UA_STR = "cancer-research-transparency/1.0 (mailto:jlaiii@users.noreply.github.com)"
HEADERS = {"User-Agent": UA_STR}


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def cached(name, url, offline, pause=1.2):
    path = os.path.join(CACHE, name + ".json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    if offline:
        return {"_error": "offline and not cached"}
    try:
        d = get(url)
    except urllib.error.HTTPError as e:
        d = {"_error": "HTTP %s" % e.code}
    except Exception as e:  # noqa: BLE001
        d = {"_error": repr(e)}
    os.makedirs(CACHE, exist_ok=True)
    with open(path, "w") as f:
        json.dump(d, f)
    time.sleep(pause)
    return d


def crossref(doi, offline):
    d = cached("crossref_" + doi.replace("/", "_"), "https://api.crossref.org/works/" + urllib.parse.quote(doi), offline)
    if "_error" in d:
        return {"crossref_error": d["_error"]}
    m = d.get("message", {})
    rel = m.get("relation") or {}
    return {
        "title": (m.get("title") or [""])[0][:200],
        "journal": (m.get("container-title") or [""])[0],
        "type": m.get("type", ""),
        "crossref_year": ((m.get("issued") or {}).get("date-parts") or [[None]])[0][0],
        "cited_by": m.get("is-referenced-by-count"),
        "update_to": [u.get("type") for u in (m.get("update-to") or [])],
        "updated_by": [u.get("type") for u in (m.get("updated-by") or [])],
        "funder": [f.get("name") for f in (m.get("funder") or []) if f.get("name")][:3],
        "has_retraction_relation": bool(rel.get("is-retracted-by")) or any(
            "retract" in (x or "") for x in
            [u.get("type") for u in (m.get("update-to") or [])] +
            [u.get("type") for u in (m.get("updated-by") or [])]),
        "corrected": bool(rel.get("is-corrected-by")),
    }


def openalex(doi, offline):
    d = cached("openalex_" + doi.replace("/", "_"), "https://api.openalex.org/works/doi:" + urllib.parse.quote(doi), offline)
    if "_error" in d:
        return {"openalex_error": d["_error"]}
    return {"openalex_id": d.get("id"), "is_retracted": d.get("is_retracted"),
            "cited_by_count": d.get("cited_by_count"), "year": d.get("publication_year"),
            "oa_pmid": (d.get("ids") or {}).get("pmid")}


def pubmed_check(pmid, offline):
    """esummary for one PMID; returns pubtypes (contains 'Retraction of Publication' etc.)."""
    if not pmid:
        return {}
    pmid = pmid.replace("https://pubmed.ncbi.nlm.nih.gov/", "").rstrip("/")
    url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=%s&retmode=json" % pmid)
    d = cached("pubmed_" + pmid, url, offline)
    if "_error" in d:
        return {"pubmed_error": d["_error"]}
    res = (d.get("result") or {}).get(pmid, {})
    return {"pubmed_title": (res.get("title") or "")[:200], "pubtypes": res.get("pubtype", [])}


def main():
    offline = "--offline" in sys.argv
    src = os.path.join(DATA, "publications.csv")
    with open(src, newline="") as f:
        rows = list(csv.DictReader(f))
    out = []
    for row in rows:
        doi = (row.get("doi") or "").strip()
        if not doi:
            continue
        cr = crossref(doi, offline)
        oa = openalex(doi, offline)
        pm = pubmed_check(oa.get("oa_pmid"), offline) if oa.get("oa_pmid") else {}
        rec = {"doi": doi, "finding_id": row.get("finding_id", ""), "role": row.get("role", "")}
        rec.update(cr)
        rec.update(oa)
        rec.update(pm)
        retracted = bool(oa.get("is_retracted")) or cr.get("has_retraction_relation")
        rec["retracted_flag"] = retracted
        out.append(rec)
        print("%-34s retracted=%-5s cite=%-6s %s" % (doi[:34], retracted, rec.get("cited_by") or rec.get("cited_by_count") or "", (cr.get("title") or cr.get("crossref_error") or "")[:60]))
    with open(os.path.join(DATA, "publications_checked.json"), "w") as f:
        json.dump(out, f, indent=2)
    print("\n%d publications checked, %d flagged retracted" % (len(out), sum(1 for r in out if r["retracted_flag"])))
    print("wrote", os.path.join(DATA, "publications_checked.json"))


if __name__ == "__main__":
    main()
