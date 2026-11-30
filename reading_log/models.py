from dataclasses import dataclass


class BookNotFoundError(Exception):
    """Raised when a book id is not in the database."""


@dataclass
class Book:
    id: int
    title: str
    author: str
    pages: int