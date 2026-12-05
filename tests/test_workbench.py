import unittest,copy,json
from pathlib import Path
from workbench import evaluate
FIXTURE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/workbench.json").read_text())
class WorkbenchTests(unittest.TestCase):
    def test_quality(self):
        r=evaluate(FIXTURE); self.assertEqual((r["tp"],r["fp"],r["fn"]),(1,1,1)); self.assertEqual(r["recall"],.5)
    def test_empty(self):
        self.assertIsNone(evaluate({"expected":[],"detected":[]})["recall"])
    def test_duplicate(self):
        with self.assertRaises(ValueError): evaluate({"expected":FIXTURE["expected"]*2,"detected":[]})
