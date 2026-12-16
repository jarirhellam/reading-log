# Reading Log CLI

**Author:** Jari Rhellam

## Description

Reading Log is a command-line application built with Python and SQLite. It allows users to manage their personal book collection and keep track of their reading progress.

The application stores books and reading sessions in a local SQLite database.

## Features

- **Add books:** Add a book with its title, author and total number of pages.
- **View books:** Display all saved books and their reading progress.
- **Log reading sessions:** Record the number of pages read for a specific book.
- **Calculate progress:** Automatically calculate the total number of pages read for each book.
- **Export reports:** Export book summaries and individual reading sessions to a CSV file that can be opened in Excel.
- **Data validation:** Prevent empty titles, invalid page counts and reading sessions for books that do not exist.

## Project Structure

```text
reading-log/
│
├── reading_log/
│   ├── __init__.py
│   ├── cli.py
│   ├── database.py
│   ├── models.py
│   └── reports.py
│
├── tests/
│   ├── test_database.py
│   └── test_reports.py
│
├── main.py
├── settings.example.json
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or newer
- No external packages are required.

The application uses Python standard-library modules such as `sqlite3`, `csv`, `json`, `datetime` and `pathlib`.

The `requirements.txt` file is empty because the application does not require external packages.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jarirhellam/reading-log.git
   ```

2. Open the project directory:

   ```bash
   cd reading-log
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment on Windows:

   ```powershell
   .venv\Scripts\activate
   ```

5. Create your local settings file by copying the example:

   ```powershell
   Copy-Item settings.example.json settings.json
   ```

## Configuration

The application uses a `settings.json` file to configure the database location.

Example:

```json
{
  "database": "reading_log.db"
}
```

The actual `settings.json` file is not included in the repository. Users must create it using `settings.example.json`.

The SQLite database is created automatically when the application starts if it does not already exist.

## Usage

Start the application:

```bash
python main.py
```

The application displays the following menu:

```text
1. Add book
2. Show books
3. Log pages
4. Export CSV report
0. Quit
```

Select an option by entering its corresponding number.

### Adding a book

Enter the book title, author and total number of pages. The application automatically assigns a unique ID to the book.

### Logging reading progress

Enter the ID of an existing book and the number of pages read. The application saves the reading session with the current date.

### Exporting a report

Select the CSV export option and enter a filename, for example:

```text
reading_report.csv
```

The report contains book summaries, reading sessions and reading progress percentages.

The CSV file is saved in the current working directory.

## Running Tests

The project uses Python's built-in `unittest` framework.

Run all tests from the project directory:

```bash
python -m unittest discover -s tests -v
```

The test suite contains seven tests covering:

- Adding and retrieving books.
- Listing books.
- Handling books that do not exist.
- Recording reading sessions.
- Rejecting invalid page counts.
- Preventing reading sessions that exceed the total number of book pages.
- Exporting CSV reports.

## Database

The application uses SQLite with two tables:

- **book:** Stores book information, including title, author and total pages.
- **session:** Stores individual reading sessions, including the book ID, date and number of pages read.

Each reading session is linked to a book through its `book_id`.

SQL queries use parameterized values with placeholders (`?`) to prevent SQL injection.