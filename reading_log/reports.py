import csv
from pathlib import Path


def export_report(log, filename):
    """Export book summaries and reading sessions to a CSV file."""
    filename = Path(filename)

    if filename.suffix.lower() != ".csv":
        filename = filename.with_suffix(".csv")

    with filename.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Record type",
            "Book ID",
            "Title",
            "Author",
            "Total pages",
            "Pages read",
            "Date",
            "Progress (%)"
        ])

        for book in log.list_books():
            pages_read = log.pages_read(book.id)
            progress = round(pages_read / book.pages * 100, 1)

            writer.writerow([
                "Book",
                book.id,
                book.title,
                book.author,
                book.pages,
                pages_read,
                "",
                progress
            ])

            for session in log.list_sessions(book.id):
                writer.writerow([
                    "Session",
                    book.id,
                    book.title,
                    book.author,
                    book.pages,
                    session[2],
                    session[1],
                    ""
                ])

    return filename