import unittest
from datetime import date

import pandas as pd

from utils.reporting import build_business_report


class BuildBusinessReportTests(unittest.TestCase):
    def test_includes_source_totals_date_range_and_category_ranking(self):
        data = pd.DataFrame(
            {
                "order_date": ["2025-01-04", "2025-01-16", "2025-02-02"],
                "product": ["Software", "Design", "Software"],
                "revenue": [1200, 500, 800],
            }
        )

        report = build_business_report(
            data,
            "Pilot data.csv",
            generated_on=date(2026, 12, 22),
        )

        self.assertIn("Source: Pilot data.csv", report)
        self.assertIn("Generated: 2026-12-22", report)
        self.assertIn("Rows analyzed: 3", report)
        self.assertIn("Date range: 2025-01-04 to 2025-02-02", report)
        self.assertIn("Total recorded value: 2,500", report)
        self.assertIn("| Software | 2,000 |", report)
        self.assertIn("currency is not inferred", report)

    def test_explains_when_numeric_measure_is_unavailable(self):
        report = build_business_report(
            pd.DataFrame({"product": ["Software", "Design"]}),
            "Products.csv",
            generated_on=date(2026, 12, 22),
        )

        self.assertIn("No numeric measure was detected", report)
        self.assertNotIn("Top categories", report)


if __name__ == "__main__":
    unittest.main()
