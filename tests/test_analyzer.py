import json
import unittest
from pathlib import Path

from src.analyzer import build_report, run


class AnalyzerTests(unittest.TestCase):
    def test_build_report_counts_records(self) -> None:
        report = build_report([
            {"dataset_id": "d_orders", "owner": "growth", "freshness_hours": 2, "null_rate": 0.01},
            {"dataset_id": "d_marketing", "owner": "marketing", "freshness_hours": 27, "null_rate": 0.16},
        ])
        self.assertEqual(report["record_count"], 2)

    def test_run_writes_output(self) -> None:
        output_path = Path("out/test-report.json")
        report = run(Path("data/datasets.ndjson"), output_path)
        on_disk = json.loads(output_path.read_text(encoding="utf-8"))
        self.assertEqual(report["record_count"], 4)
        self.assertIn("quality_bands", on_disk)


if __name__ == "__main__":
    unittest.main()
