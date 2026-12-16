import csv
import sqlite3
import tempfile
import unittest
from pathlib import Path

from reading_log.database import ReadingLog
from reading_log.reports import export_report


class TestReports(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.log = ReadingLog(self.connection)

    def tearDown(self):
        self.log.close()

    def test_export_report(self):
        book = self.log.add_book("Harry Potter", "J.K. Rowling", 367)
        self.log.log(book.id, 50)

        with tempfile.TemporaryDirectory() as temp_dir:
            filename = Path(temp_dir) / "report.csv"

            result = export_report(self.log, filename)

            self.assertTrue(result.exists())

            with result.open(encoding="utf-8-sig", newline="") as file:
                rows = list(csv.reader(file))

            self.assertEqual(rows[1][0], "Book")
            self.assertEqual(rows[1][2], "Harry Potter")
            self.assertEqual(rows[1][5], "50")
            self.assertEqual(rows[2][0], "Session")
            self.assertEqual(rows[2][5], "50")


if __name__ == "__main__":
    unittest.main()