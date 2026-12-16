from dataclasses import dataclass


class BookNotFoundError(Exception):
    """Raised when a book cannot be found."""


@dataclass
class Book:
    """Represent a book in the reading log."""

    id: int
    title: str
    author: str
    pages: int

    def __post_init__(self):
        if not self.title.strip():
            raise ValueError("Book title cannot be empty.")

        if not self.author.strip():
            raise ValueError("Author cannot be empty.")

        if self.pages <= 0:
            raise ValueError("Pages must be greater than zero.")