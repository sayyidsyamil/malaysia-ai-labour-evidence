import csv
import tempfile
import unittest
from datetime import date
from pathlib import Path

from src.analyse import align_series, matched_half_year, read_series


class DataValidationTests(unittest.TestCase):
    def fixture(self, rows, columns=("date", "u_rate")):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        path = Path(temporary.name) / "test.csv"
        with path.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(columns)
            writer.writerows(rows)
        return path

    def test_duplicate_month_rejected(self):
        path = self.fixture([("2026-01-01", 3), ("2026-01-01", 3)])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_series(path, ("u_rate",))

    def test_missing_month_rejected(self):
        path = self.fixture([("2026-01-01", 3), ("2026-03-01", 3)])
        with self.assertRaisesRegex(ValueError, "Missing monthly"):
            read_series(path, ("u_rate",))

    def test_nonfinite_value_rejected(self):
        path = self.fixture([("2026-01-01", "nan")])
        with self.assertRaisesRegex(ValueError, "Invalid value"):
            read_series(path, ("u_rate",))

    def test_missing_column_rejected(self):
        path = self.fixture([("2026-01-01", 3)])
        with self.assertRaisesRegex(ValueError, "Missing required"):
            read_series(path, ("absent",))

    def test_cutoff_excludes_future(self):
        path = self.fixture([("2026-11-01", 3), ("2026-12-01", 3), ("2027-01-01", 3)])
        self.assertEqual(len(read_series(path, ("u_rate",))), 2)

    def test_alignment_does_not_forward_fill(self):
        overall = [{"date": date(2026, 6, 1), "u_rate": 3.0}, {"date": date(2026, 7, 1), "u_rate": 2.9}]
        youth = [{"date": date(2026, 6, 1), "u_rate_15_24": 10.2}]
        joined = align_series(overall, youth)
        self.assertEqual(len(joined), 1)
        self.assertAlmostEqual(joined[0]["youth_total_gap_pp"], 7.2)

    def test_half_year_requires_all_six_months(self):
        with self.assertRaisesRegex(ValueError, "all six"):
            matched_half_year([], 2026)

    def test_half_year_equal_weight_monthly_mean(self):
        youth_rates = (10, 10.4, 10.1, 10.6, 10.3, 10.8)
        rows = [{"date": date(2026, month, 1), "u_rate": 3 + (month - 1) / 10, "u_rate_15_24": youth_rate, "youth_total_gap_pp": youth_rate - 3 - (month - 1) / 10} for month, youth_rate in enumerate(youth_rates, 1)]
        result = matched_half_year(rows, 2026)
        self.assertEqual(result["overall_mean_rate"], 3.25)
        self.assertEqual(result["youth_mean_rate"], 10.366667)
        self.assertEqual(result["mean_gap_pp"], 7.116667)

    def test_frozen_snapshot_endpoint_and_gap(self):
        root = Path(__file__).resolve().parents[1]
        overall = read_series(root / "data/raw/lfs_month.csv", ("u_rate",))
        youth = read_series(root / "data/raw/lfs_month_youth.csv", ("u_rate_15_24",))
        joined = align_series(overall, youth)
        self.assertEqual(len(joined), 126)
        self.assertEqual(overall[-1]["date"], date(2026, 9, 1))
        self.assertEqual(joined[-1]["date"], date(2026, 6, 1))
        self.assertAlmostEqual(joined[-1]["youth_total_gap_pp"], 7.2)


if __name__ == "__main__":
    unittest.main()
