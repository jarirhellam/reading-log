from pathlib import Path

from reading_log.models import BookNotFoundError
from reading_log.reports import export_report


def _add_book(log):
    """Ask the user for book details and add the book."""
    title = input("Title: ").strip()
    author = input("Author: ").strip()

    if not title or not author:
        print("Title and author cannot be empty.")
        return

    try:
        pages = int(input("Pages: ").strip())
        if pages <= 0:
            print("Pages must be greater than zero.")
            return
    except ValueError:
        print("Pages must be a whole number.")
        return

    try:
        book = log.add_book(title, author, pages)
    except ValueError as exc:
        print(f"Could not add book: {exc}")
        return

    print(f"Added: {book.title} ({book.id})")


def _show_books(log):
    """Print all books and their reading progress."""
    books = log.list_books()

    if not books:
        print("No books yet.")
        return

    for book in books:
        read = log.pages_read(book.id)
        print(
            f"{book.id}: {book.title} by {book.author} "
            f"({read}/{book.pages} pages)"
        )


def _log_pages(log):
    """Record read pages for an existing book."""
    try:
        book_id = int(input("Book id: ").strip())
        pages = int(input("Pages read: ").strip())

        if book_id <= 0 or pages <= 0:
            print("Book id and pages read must be greater than zero.")
            return

    except ValueError:
        print("Please enter whole numbers.")
        return

    try:
        log.log(book_id, pages)
    except BookNotFoundError as exc:
        print(exc)
    except ValueError as exc:
        print(f"Could not log pages: {exc}")
    else:
        print("Session recorded.")


def _export_report(log):
    """Ask for a filename and export the reading report."""
    filename = input("CSV filename (e.g. reading_report.csv): ").strip()

    if not filename:
        print("Filename cannot be empty.")
        return

    try:
        path = export_report(log, filename)
    except OSError as exc:
        print(f"Could not export report: {exc}")
        return

    print(f"Report exported successfully: {path}")


def run(log):
    """Run the interactive command-line menu."""
    while True:
        print(
            "\n1. Add book"
            "\n2. Show books"
            "\n3. Log pages"
            "\n4. Export CSV report"
            "\n0. Quit"
        )

        choice = input("Choice: ").strip()

        if choice == "1":
            _add_book(log)
        elif choice == "2":
            _show_books(log)
        elif choice == "3":
            _log_pages(log)
        elif choice == "4":
            _export_report(log)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")