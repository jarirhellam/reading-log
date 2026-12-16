import sqlite3
import unittest

from reading_log.database import ReadingLog
from reading_log.models import BookNotFoundError


class TestReadingLog(unittest.TestCase):

    def setUp(self):
        """Create a temporary in-memory database for each test."""
        self.connection = sqlite3.connect(":memory:")
        self.log = ReadingLog(self.connection)

    def tearDown(self):
        """Close the database connection after each test."""
        self.log.close()

    def test_add_book(self):
        book = self.log.add_book("The Hobbit", "J.R.R. Tolkien", 310)

        self.assertEqual(book.title, "The Hobbit")
        self.assertEqual(book.author, "J.R.R. Tolkien")
        self.assertEqual(book.pages, 310)

    def test_list_books(self):
        self.log.add_book("The Hobbit", "J.R.R. Tolkien", 310)

        books = self.log.list_books()

        self.assertEqual(len(books), 1)
        self.assertEqual(books[0].title, "The Hobbit")

    def test_log_pages(self):
        book = self.log.add_book("The Hobbit", "J.R.R. Tolkien", 310)

        self.log.log(book.id, 50)

        self.assertEqual(self.log.pages_read(book.id), 50)

    def test_book_not_found(self):
        with self.assertRaises(BookNotFoundError):
            self.log.get_book(999)

    def test_add_book_rejects_invalid_pages(self):
        with self.assertRaises(ValueError):
            self.log.add_book("The Hobbit", "J.R.R. Tolkien", 0)

        with self.assertRaises(ValueError):
            self.log.add_book("The Hobbit", "J.R.R. Tolkien", -10)

    def test_log_rejects_more_pages_than_book(self):
        book = self.log.add_book("The Hobbit", "J.R.R. Tolkien", 310)

        with self.assertRaises(ValueError):
            self.log.log(book.id, 400)

        self.assertEqual(self.log.pages_read(book.id), 0)


if __name__ == "__main__":
    unittest.main()