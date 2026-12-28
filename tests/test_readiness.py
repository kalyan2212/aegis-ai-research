"""Input validation tests only. No research data or efficacy tests."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from evaluation import readiness


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(readiness.TEMPLATE.read_text(encoding="utf-8"))

    def test_blank_template(self):
        actual = readiness.check(self.data)
        self.assertEqual([g[0] for g in actual], ["G1", "G2", "G3", "G4", "G5", "G6"])
        self.assertTrue(all(not gaps and len(unknown) == len(self.data[k])
                            for k, _, gaps, unknown in actual))
        self.assertIn("First incomplete gate: G1", readiness.report(self.data))

    def test_unknown_and_absent_are_distinct(self):
        self.data["G1"]["version_identified"] = True
        self.data["G1"]["access_observed"] = False
        self.assertEqual(readiness.check(self.data)[0][2:], (["access_observed"], ["coverage_checked"]))

    def test_gaps_survive_later_declarations(self):
        for group in self.data.values():
            group.update(dict.fromkeys(group, True))
        for key in self.data:
            field = next(iter(self.data[key]))
            self.data[key][field] = False
            self.assertIn("First incomplete gate: " + key, readiness.report(self.data))
            self.data[key][field] = True
        report = readiness.report(self.data)
        self.assertIn("Self-report only", report)
        self.assertNotIn("passed", report.lower())
        self.assertIn("none declared", report)

    def test_invalid_values(self):
        for v in (0, 1, 0.0, "true", [], {}, "passed"):
            with self.subTest(value=v), self.assertRaises(ValueError):
                self.data["G1"]["access_observed"] = v
                readiness.check(self.data)

    def test_strict_shape(self):
        for obj in ([], {}, dict(self.data, G7={}), dict(self.data, G1=None),
                    dict(self.data, G2={}), dict(self.data, G4=dict(self.data["G4"], note="x"))):
            with self.subTest(obj=obj), self.assertRaises(ValueError):
                readiness.check(obj)

    def test_duplicate_json_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "duplicate.json"
            p.write_text('{"G1":{"x":true,"x":null}}', encoding="utf-8")
            res = subprocess.run([sys.executable, "-B", "-m", "evaluation.readiness", str(p)],
                                 cwd=readiness.TEMPLATE.parents[1], text=True, capture_output=True)
            self.assertEqual(res.returncode, 2)
            self.assertIn("Duplicate input field", res.stderr)
            self.assertFalse(res.stdout)
