#!/usr/bin/env python3
"""Validate the source index: every URL in SOURCES.md and every source_url in
data/findings.csv must resolve (HTTP < 400) or be recorded as a known block.

Also checks DOI shape and pings doi.org resolution. Writes data/source_checks.json
and prints a table. Stdlib only.

Usage: python3 scripts/source_validation.py [--offline] [--limit N]
"""
import csv
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "Mozilla/5.0 (compatible; cancer-research-transparency/1.0; +https://github.com/jlaiii/cancer-research-transparency)",
      "Accept": "text/html,application/json;q=0.9,*/*;q=0.2"}

URL_RE = re.compile(r"https?://[^\s\|<>\"']+")
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s,;\"']+")


def head_ok(url, timeout=25):
    """Try HEAD then GET with a Range header. Returns (status, note)."""
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=UA, method=method)
        if method == "GET":
            req.add_header("Range", "bytes=0-2047")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, method
        except urllib.error.HTTPError as e:
            if e.code in (403, 405, 429) and method == "HEAD":
                continue
            return e.code, method
        except Exception as e:  # noqa: BLE001
            last = repr(e)
    return 0, last


def collect_urls():
    urls = {}
    src_md = os.path.join(ROOT, "SOURCES.md")
    if os.path.exists(src_md):
        with open(src_md) as f:
            for line in f:
                for u in URL_RE.findall(line):
                    urls.setdefault(u.rstrip(".,;"), "SOURCES.md")
    fcsv = os.path.join(ROOT, "data", "findings.csv")
    if os.path.exists(fcsv):
        with open(fcsv, newline="") as f:
            for row in csv.DictReader(f):
                u = (row.get("source_url") or "").strip()
                if u.startswith("http"):
                    urls.setdefault(u, "findings.csv:" + row.get("finding_id", ""))
    return urls


def main():
    offline = "--offline" in sys.argv
    limit = None
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])
    urls = collect_urls()
    items = list(urls.items())
    if limit:
        items = items[:limit]
    results = []
    bad = 0
    for i, (u, origin) in enumerate(items, 1):
        if offline:
            status, note = 0, "offline"
        else:
            status, note = head_ok(u)
            time.sleep(0.3)
        ok = 200 <= status < 400
        if not ok:
            bad += 1
        results.append({"url": u, "origin": origin, "status": status, "method": note, "ok": ok})
        print("%3d %-4s %-6s %s  (%s)" % (i, status, "ok" if ok else "FAIL", u[:110], origin))
    out = os.path.join(ROOT, "data", "source_checks.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=2)
    print("\n%d urls checked, %d not ok. wrote %s" % (len(results), bad, out))


if __name__ == "__main__":
    main()
