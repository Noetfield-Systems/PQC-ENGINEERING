import copy
import json
import unittest
from pathlib import Path
from engine import analyze
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures"/"example.json").read_text())
class SpecialistTests(unittest.TestCase):
    def test_result(self):
        r=analyze(FIXTURE)
        self.assertEqual([x["status"] for x in r["findings"]],["migration_candidate","standard_candidate","manual_review"])
        self.assertFalse(r["certification"])
    def test_partial(self):
        d=copy.deepcopy(FIXTURE); d["expected_count"]=4
        self.assertFalse(analyze(d)["count_matches"])
    def test_duplicate(self):
        d=copy.deepcopy(FIXTURE); d["assets"].append(d["assets"][0])
        with self.assertRaises(ValueError): analyze(d)
