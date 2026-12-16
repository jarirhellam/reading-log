from datetime import date
import sqlite3

from reading_log.models import Book, BookNotFoundError


SCHEMA = """
CREATE TABLE IF NOT EXISTS book (
    id     INTEGER PRIMARY KEY,
    title  TEXT NOT NULL,
    author TEXT NOT NULL,
    pages  INTEGER NOT NULL CHECK (pages > 0)
);

CREATE TABLE IF NOT EXISTS session (
    id      INTEGER PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES book (id),
    day     TEXT NOT NULL,
    pages   INTEGER NOT NULL CHECK (pages > 0)
);
"""


class ReadingLog:
    """Owns a connection to a reading-log database."""

    def __init__(self, connection):
        self._connection = connection
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(SCHEMA)

    def add_book(self, title, author, pages):
        """Insert a book and return it, with its new id."""
        title = title.strip()
        author = author.strip()

        if not title:
            raise ValueError("Book title cannot be empty.")

        if not author:
            raise ValueError("Author cannot be empty.")

        if not isinstance(pages, int) or isinstance(pages, bool) or pages <= 0:
            raise ValueError("Pages must be a positive whole number.")

        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO book (title, author, pages) VALUES (?, ?, ?)",
                (title, author, pages),
            )

        return Book(cursor.lastrowid, title, author, pages)

    def get_book(self, book_id):
        """Return the book with this id, or raise BookNotFoundError."""
        row = self._connection.execute(
            "SELECT id, title, author, pages FROM book WHERE id = ?",
            (book_id,),
        ).fetchone()

        if row is None:
            raise BookNotFoundError(f"There is no book {book_id}.")

        return Book(*row)

    def list_books(self):
        """Return all books ordered by id."""
        rows = self._connection.execute(
            "SELECT id, title, author, pages FROM book ORDER BY id"
        ).fetchall()

        return [Book(*row) for row in rows]

    def log(self, book_id, pages, day=None):
        """Record pages read for a book on a given day."""
        book = self.get_book(book_id)

        if not isinstance(pages, int) or isinstance(pages, bool) or pages <= 0:
            raise ValueError("Pages read must be a positive whole number.")

        if pages > book.pages:
            raise ValueError("Pages read cannot exceed the total pages of the book.")

        if day is None:
            day = date.today()

        if isinstance(day, date):
            day = day.isoformat()

        with self._connection:
            self._connection.execute(
                "INSERT INTO session (book_id, day, pages) VALUES (?, ?, ?)",
                (book_id, day, pages),
            )

    def pages_read(self, book_id):
        """Return the total number of pages read in a book."""
        self.get_book(book_id)

        (total,) = self._connection.execute(
            "SELECT COALESCE(SUM(pages), 0) FROM session WHERE book_id = ?",
            (book_id,),
        ).fetchone()

        return total

    def list_sessions(self, book_id):
        """Return all reading sessions for a book, ordered by date."""
        self.get_book(book_id)

        return self._connection.execute(
            """
            SELECT id, day, pages
            FROM session
            WHERE book_id = ?
            ORDER BY day, id
            """,
            (book_id,),
        ).fetchall()

    def close(self):
        """Close the connection."""
        self._connection.close()