"""Entry point for the SalesClean Report Generator command-line tool."""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sales_transactions.csv"


def load_rows(csv_path):
    """Read raw sales transaction rows from a CSV file as dictionaries of strings."""
    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        return list(reader)


def main():
    """Load the raw sales CSV and report the number of rows read."""
    try:
        raw_rows = load_rows(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: Input file not found at {DATA_PATH}")
        return

    print(f"Rows read: {len(raw_rows)}")


if __name__ == "__main__":
    main()
