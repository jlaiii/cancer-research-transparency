#!/usr/bin/env python3
"""Fetch all completed interventional 'cancer' trials with PCD 2016-2021 from ClinicalTrials.gov v2."""
import json, time, urllib.request, urllib.parse, csv, sys

BASE = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = ",".join([
    "NCTId","BriefTitle","OverallStatus","HasResults","LeadSponsorName","LeadSponsorClass",
    "PrimaryCompletionDate","PrimaryCompletionDateType","ResultsFirstPostDate","ResultsFirstPostDateType","StudyType","Phase","EnrollmentCount","StartDate",
    "CompletionDate",
])
ADV = ("AREA[StudyType]INTERVENTIONAL AND "
       "AREA[PrimaryCompletionDate]RANGE[2016-01-01,2021-12-31]")

def fetch(token=None):
    q = (f"{BASE}?query.cond=cancer&filter.overallStatus=COMPLETED"
         f"&filter.advanced={urllib.parse.quote(ADV)}&pageSize=1000"
         f"&fields={FIELDS}&countTotal=true")
    if token:
        q += "&pageToken=" + urllib.parse.quote(token)
    req = urllib.request.Request(q, headers={"User-Agent":"transparency-research/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r), q

rows = []
token = None
total = None
page = 0
while True:
    d, url = fetch(token)
    if total is None:
        total = d.get("totalCount")
        print("URL:", url, flush=True)
        print("totalCount:", total, flush=True)
    for st in d.get("studies", []):
        p = st.get("protocolSection", {})
        idm = p.get("identificationModule", {})
        sm = p.get("statusModule", {})
        sp = p.get("sponsorCollaboratorsModule", {})
        dm = p.get("designModule", {})
        rows.append({
            "nct": idm.get("nctId"),
            "title": idm.get("briefTitle"),
            "status": sm.get("overallStatus"),
            "hasResults": st.get("hasResults"),
            "sponsor": (sp.get("leadSponsor") or {}).get("name"),
            "sponsorClass": (sp.get("leadSponsor") or {}).get("class"),
            "pcd": (sm.get("primaryCompletionDateStruct") or {}).get("date"),
            "pcdType": (sm.get("primaryCompletionDateStruct") or {}).get("type"),
            "rfp": (sm.get("resultsFirstPostDateStruct") or {}).get("date"),
            "start": (sm.get("startDateStruct") or {}).get("date"),
            "completion": (sm.get("completionDateStruct") or {}).get("date"),
            "studyType": dm.get("studyType"),
            "phases": ";".join(dm.get("phases") or []),
            "enrollment": (dm.get("enrollmentInfo") or {}).get("count"),
            "conditions": ";".join(p.get("conditionsModule", {}).get("conditions") or []),
        })
    page += 1
    token = d.get("nextPageToken")
    print(f"page {page}: got {len(d.get('studies',[]))} rows, running total {len(rows)}", flush=True)
    if not token:
        break
    time.sleep(0.3)

print("FINAL rows:", len(rows), "totalCount:", total)
with open("registry_sample.json","w") as f:
    json.dump({"query_url": fetch.__doc__, "total": total, "rows": rows}, f)
with open("registry_all.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
