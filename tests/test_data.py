import unittest

from utils.data import (
    format_total,
    load_sample_data,
    preferred_category,
    preferred_measure,
    read_csv_file,
)


class ReadCsvFileTests(unittest.TestCase):
    def test_strips_header_whitespace_and_preserves_rows(self):
        data = read_csv_file(b" product , revenue \nSoftware,1200\n")

        self.assertEqual(list(data.columns), ["product", "revenue"])
        self.assertEqual(
            data.iloc[0].to_dict(),
            {"product": "Software", "revenue": 1200},
        )

    def test_handles_utf8_bom_and_empty_lines_before_header(self):
        data = read_csv_file(b"\xef\xbb\xbf\nproduct,revenue\nSoftware,1200\n")

        self.assertEqual(list(data.columns), ["product", "revenue"])

    def test_rejects_duplicate_headers_after_normalization(self):
        with self.assertRaisesRegex(ValueError, "Column names must be unique"):
            read_csv_file(b"product,product\nSoftware,Consulting\n")

        with self.assertRaisesRegex(ValueError, "Column names must be unique"):
            read_csv_file(b"product, product \nSoftware,Consulting\n")

    def test_rejects_blank_column_name(self):
        with self.assertRaisesRegex(ValueError, "Every column must have a name"):
            read_csv_file(b",revenue\nSoftware,1200\n")

    def test_rejects_header_without_data_rows(self):
        with self.assertRaisesRegex(ValueError, "headers but no data rows"):
            read_csv_file(b"product,revenue\n")


class SampleDataTests(unittest.TestCase):
    def test_sample_totals_and_preferred_columns(self):
        data = load_sample_data()

        self.assertEqual(len(data), 12)
        self.assertEqual(data["revenue"].sum(), 16100)
        self.assertEqual(preferred_measure(data), "revenue")
        self.assertEqual(preferred_category(data), "product")
        self.assertEqual(
            data.groupby("product")["revenue"].sum().idxmax(),
            "Software",
        )
        self.assertEqual(
            data.groupby("product")["revenue"].sum().max(),
            8400,
        )

    def test_format_total_does_not_assume_currency(self):
        self.assertEqual(format_total(16100), "16,100")
        self.assertEqual(format_total(12.5), "12.50")


if __name__ == "__main__":
    unittest.main()
