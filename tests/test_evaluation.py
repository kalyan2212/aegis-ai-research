"""Numbers below are unit test inputs only. They describe no research run."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from evaluation import delay, scorecard


class DelayTests(unittest.TestCase):
    def test_scores(self):
        original, fresh = delay.summarize().values()
        self.assertEqual((original["rule"], original["neural"], original["n"]), (3, 0, 3))
        self.assertEqual((fresh["rule"], fresh["neural"], fresh["n"]), (5, 1, 12))
        self.assertEqual(delay.report(), delay.TABLE.with_name("expected.txt").read_text().strip())

    def modified(self, rows):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "table.csv"
            path.write_text("\n".join(rows))
            return delay.summarize(path)

    def test_bad_table(self):
        rows = delay.TABLE.read_text().splitlines()
        for bad in (rows[:-1], rows + [rows[-1]], [*rows[:-1], rows[-1].replace("fresh", "original")],
                    [*rows[:-1], rows[-1].replace("2.4503", "NaN")]):
            with self.assertRaises(ValueError):
                self.modified(bad)

    def test_tied_cost_is_no_win(self):
        rows = delay.TABLE.read_text().replace("2.2312", "2.7200").splitlines()
        self.assertEqual(self.modified(rows)["fresh"]["neural"], 0)


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.empty = json.loads(scorecard.TEMPLATE.read_text())
        self.fixture = dict(self.empty, matched=True, seconds=7200, defender_start=[3, 10],
                            defender_end=[6, 10], opponent_start=[1, 10], opponent_end=[2, 10],
                            first_defender=[1, 5], first_control=[2, 5], first_rule=[1, 5],
                            first_without_feedback=[0, 5], on_time_defender=[8, 10],
                            on_time_control=[10, 10], minimum_on_time=[9, 10])

    def test_units_and_signs(self):
        self.assertEqual(scorecard.compute(self.fixture), {
            "speed_gap_pp_hour": 10, "first_saved_vs_control_pp": 20,
            "first_saved_vs_rule_pp": 0, "first_saved_vs_no_feedback_pp": -20,
            "on_time_margin_pp": -10, "on_time_gap_vs_control_pp": -20,
        })

    def test_unknowns(self):
        for obj in [self.empty, dict(self.fixture, matched=False), dict(self.fixture, matched=None)]:
            self.assertTrue(all(v is None for v in scorecard.compute(obj).values()))

    def test_partial(self):
        partial = scorecard.compute(dict(self.fixture, first_control=None, seconds=None))
        self.assertIsNone(partial["speed_gap_pp_hour"])
        self.assertIsNone(partial["first_saved_vs_control_pp"])
        self.assertEqual(partial["first_saved_vs_rule_pp"], 0)

    def test_invalid(self):
        for patch in (dict(seconds=0), dict(matched=1), dict(first_control=[1, 4]),
                      dict(first_control=[6, 5]), dict(first_control=[True, 5]),
                      dict(extra=True), dict(on_time_defender=[0, 0]), dict(seconds=-1)):
            with self.assertRaises(ValueError):
                scorecard.compute(dict(self.fixture, **patch))

    def test_duplicate_input(self):
        with self.assertRaises(ValueError):
            scorecard.read_fields([("seconds", 1), ("seconds", 2)])


if __name__ == "__main__":
    unittest.main()
