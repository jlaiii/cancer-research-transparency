"""Sanity tests for the evidence database and CSVs.

Run with:  python3 -m unittest discover -s tests -v
No third-party dependencies.
"""
import csv
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

ALLOWED_STATUS = {"CONFIRMED", "SUPPORTED", "UNRESOLVED", "DISPROVEN"}


def load_csv(name):
    p = os.path.join(DATA, name)
    if not os.path.exists(p):
        return None
    with open(p, newline="") as f:
        return list(csv.DictReader(f))


class TestFindings(unittest.TestCase):
    def setUp(self):
        self.rows = load_csv("findings.csv")
        if self.rows is None:
            self.skipTest("data/findings.csv not built yet")

    def test_not_empty(self):
        self.assertGreater(len(self.rows), 20, "expected a populated evidence database")

    def test_unique_ids(self):
        ids = [r["finding_id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)), "duplicate finding_id")

    def test_status_values(self):
        bad = [r["finding_id"] for r in self.rows if r.get("status") not in ALLOWED_STATUS]
        self.assertEqual(bad, [], "invalid status values")

    def test_every_finding_has_a_url(self):
        bad = [r["finding_id"] for r in self.rows if not (r.get("source_url") or "").startswith("http")]
        self.assertEqual(bad, [], "findings with no source URL")

    def test_confidence_values(self):
        bad = [r["finding_id"] for r in self.rows if r.get("confidence") not in {"HIGH", "MEDIUM", "LOW"}]
        self.assertEqual(bad, [], "invalid confidence values")

    def test_no_placeholder_text(self):
        pat = re.compile(r"\b(TODO|TBD|lorem ipsum|FIXME|PLACEHOLDER)\b", re.I)
        bad = [r["finding_id"] for r in self.rows
               if any(pat.search(str(v)) for v in r.values())]
        self.assertEqual(bad, [], "placeholder text in findings")


class TestTrials(unittest.TestCase):
    def setUp(self):
        self.rows = load_csv("trials.csv")
        if self.rows is None:
            self.skipTest("data/trials.csv not built yet")

    def test_nct_shape(self):
        for r in self.rows:
            self.assertRegex(r["nct_id"], r"^NCT\d{8}$", "bad NCT id: %r" % r["nct_id"])

    def test_unique_nct(self):
        ids = [r["nct_id"] for r in self.rows]
        self.assertEqual(len(ids), len(set(ids)), "duplicate NCT id")

    def test_has_doi_or_note(self):
        missing = [r["nct_id"] for r in self.rows
                   if not (r.get("published_doi") or "").strip() and not (r.get("note") or "").strip()]
        self.assertEqual(missing, [], "trial has neither a published DOI nor a note explaining why")


class TestPublications(unittest.TestCase):
    def setUp(self):
        self.rows = load_csv("publications.csv")
        if self.rows is None:
            self.skipTest("data/publications.csv not built yet")

    def test_doi_shape(self):
        pat = re.compile(r"^10\.\d{4,9}/\S+$")
        bad = [r.get("doi") for r in self.rows if not pat.match((r.get("doi") or "").strip())]
        self.assertEqual(bad, [], "malformed DOI")

    def test_has_source_url(self):
        bad = [r.get("doi") for r in self.rows if not (r.get("source_url") or "").startswith("http")]
        self.assertEqual(bad, [], "publication row without a source URL")


class TestFinancialDisclosures(unittest.TestCase):
    def setUp(self):
        self.rows = load_csv("financial-disclosures.csv")
        if self.rows is None:
            self.skipTest("data/financial-disclosures.csv not built yet")

    def test_has_amount_and_source(self):
        for r in self.rows:
            self.assertTrue((r.get("source_url") or "").startswith("http"), r)
            self.assertTrue((r.get("value") or "").strip(), r)


class TestMetadata(unittest.TestCase):
    def test_metadata_json_parses(self):
        p = os.path.join(ROOT, "metadata.json")
        if not os.path.exists(p):
            self.skipTest("metadata.json not built yet")
        with open(p) as f:
            d = json.load(f)
        self.assertIn("findings", d)
        self.assertTrue(d["findings"])


if __name__ == "__main__":
    unittest.main()
