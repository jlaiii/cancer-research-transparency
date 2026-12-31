#!/usr/bin/env python3
"""Compare ClinicalTrials.gov registry records with what the curated trials.csv claims.

Reads  data/trials.csv  (one row per trial, columns below), fetches the live
ClinicalTrials.gov v2 record for each NCT id, and writes
data/trials_enriched.json  plus a human table on stdout.

Columns of data/trials.csv (header row required):
  nct_id, trial_acronym, short_title, topic, sponsor, sponsor_type,
  primary_completion_date, results_first_post_date, has_results,
  published_doi, published_primary_endpoint, note

Only stdlib is used so the script runs anywhere.
Usage:  python3 scripts/trial_comparison.py [--offline]
        --offline reuses data/trials_raw/<nct>.json if present (no network).
"""
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
RAW = os.path.join(DATA, "trials_raw")
API = "https://clinicaltrials.gov/api/v2/studies/"
UA = {"User-Agent": "cancer-research-transparency/1.0 (public research; contact jlaiii@users.noreply.github.com)"}


def fetch_json(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def get_study(nct, offline=False):
    cache = os.path.join(RAW, nct + ".json")
    if offline and os.path.exists(cache):
        with open(cache) as f:
            return json.load(f)
    if not offline:
        try:
            study = fetch_json(API + nct)
            os.makedirs(RAW, exist_ok=True)
            with open(cache, "w") as f:
                json.dump(study, f)
            return study
        except urllib.error.HTTPError as e:
            return {"_error": "HTTP %s" % e.code}
        except Exception as e:  # noqa: BLE001 - record, never crash the sweep
            return {"_error": repr(e)}
    return {"_error": "not cached"}


def extract(study):
    """Pull the fields we compare from a v2 study JSON. Returns dict of primitives."""
    out = {"hasResults": None, "overallStatus": "", "leadSponsor": "", "sponsorClass": "",
           "startDate": "", "primaryCompletionDate": "", "completionDate": "",
           "resultsFirstPostDate": "", "enrollment": "", "primaryOutcomes": [],
           "conditions": [], "phase": [], "primaryOutcomeTimes": []}
    if "_error" in study:
        out["error"] = study["_error"]
        return out
    ps = study.get("protocolSection", {})
    out["hasResults"] = study.get("hasResults")
    sm = ps.get("statusModule", {})
    out["overallStatus"] = sm.get("overallStatus", "")
    out["startDate"] = (sm.get("startDateStruct") or {}).get("date", "")
    out["primaryCompletionDate"] = (sm.get("primaryCompletionDateStruct") or {}).get("date", "")
    out["completionDate"] = (sm.get("completionDateStruct") or {}).get("date", "")
    out["resultsFirstPostDate"] = (sm.get("resultsFirstPostDateStruct") or {}).get("date", "")
    sp = ps.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}) or {}
    out["leadSponsor"] = sp.get("name", "")
    out["sponsorClass"] = sp.get("class", "")
    out["enrollment"] = (ps.get("designModule", {}).get("enrollmentInfo", {}) or {}).get("count", "")
    out["phase"] = ps.get("designModule", {}).get("phases", []) or []
    out["conditions"] = ps.get("conditionsModule", {}).get("conditions", []) or []
    for om in ps.get("outcomesModule", {}).get("primaryOutcomes", []) or []:
        out["primaryOutcomes"].append(om.get("measure", ""))
        out["primaryOutcomeTimes"].append(om.get("timeFrame", ""))
    return out


def days_between(a, b):
    """a, b are 'YYYY-MM-DD' or 'YYYY-MM'; returns int days or None."""
    from datetime import date

    def parse(s):
        parts = [int(x) for x in s.split("-")]
        while len(parts) < 3:
            parts.append(15)  # midpoint for month-precision dates
        return date(*parts)

    if not a or not b:
        return None
    try:
        return (parse(b) - parse(a)).days
    except Exception:  # noqa: BLE001
        return None


def main():
    offline = "--offline" in sys.argv
    with open(os.path.join(DATA, "trials.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    enriched = []
    for i, row in enumerate(rows, 1):
        nct = (row.get("nct_id") or "").strip()
        if not nct:
            continue
        study = get_study(nct, offline=offline)
        rec = extract(study)
        rec["nct_id"] = nct
        rec["trial_acronym"] = row.get("trial_acronym", "")
        rec["topic"] = row.get("topic", "")
        rec["csv_primary_completion_date"] = row.get("primary_completion_date", "")
        rec["csv_has_results"] = row.get("has_results", "")
        rec["csv_published_primary_endpoint"] = row.get("published_primary_endpoint", "")
        rec["csv_published_doi"] = row.get("published_doi", "")
        rec["days_completion_to_results_post"] = days_between(
            rec["primaryCompletionDate"], rec["resultsFirstPostDate"])
        rec["registry_matches_csv_has_results"] = (
            str(rec["hasResults"]).lower() == (row.get("has_results") or "").strip().lower()
            if row.get("has_results") else "")
        enriched.append(rec)
        print("%-13s %-22s results=%-5s sponsor=%-28s pcd=%-10s rfp=%-10s lag=%s %s" % (
            nct, rec["overallStatus"][:22], rec["hasResults"], rec["leadSponsor"][:28],
            rec["primaryCompletionDate"], rec["resultsFirstPostDate"],
            rec.get("days_completion_to_results_post", ""), rec.get("error", "")))
        if not offline:
            time.sleep(0.4)  # be polite to the API
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, "trials_enriched.json"), "w") as f:
        json.dump(enriched, f, indent=2)
    # summary
    lags = sorted(x["days_completion_to_results_post"] for x in enriched
                  if isinstance(x.get("days_completion_to_results_post"), int))
    n = len(enriched)
    with_res = sum(1 for x in enriched if x["hasResults"])
    print("\n%d trials; %d with results posted on the registry" % (n, with_res))
    if lags:
        mid = lags[len(lags) // 2]
        print("median days primary-completion -> results-first-posted: %d (n=%d)" % (mid, len(lags)))
    print("wrote", os.path.join(DATA, "trials_enriched.json"))


if __name__ == "__main__":
    main()
