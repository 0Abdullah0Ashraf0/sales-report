"""Entry point for the SalesClean Report Generator command-line tool."""

import csv
from pathlib import Path

from cleaning import clean_row
from reporting import build_summary
from validation import validate_row

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sales_transactions.csv"


def load_rows(csv_path):
    """Read raw sales transaction rows from a CSV file as dictionaries of strings."""
    with csv_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        return list(reader)


def process_rows(raw_rows):
    """Clean and validate all raw rows, separating valid rows from rejected rows."""
    valid_rows = []
    rejected_rows = []
    seen_ids = set()

    for row_number, raw_row in enumerate(raw_rows, start=1):
        cleaned_row = clean_row(raw_row)
        try:
            validated_row = validate_row(cleaned_row, seen_ids)
        except ValueError as error:
            rejected_rows.append(
                (row_number, cleaned_row["transaction_id"], str(error))
            )
            continue
        valid_rows.append(validated_row)

    return valid_rows, rejected_rows


def main():
    """Load, clean, validate and summarize the sales CSV."""
    try:
        raw_rows = load_rows(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: Input file not found at {DATA_PATH}")
        return

    valid_rows, rejected_rows = process_rows(raw_rows)
    summary = build_summary(len(raw_rows), valid_rows, rejected_rows)
    print(f"Rows read: {summary['rows_read']}")
    print(f"Valid rows: {summary['valid_count']}")
    print(f"Rejected rows: {summary['rejected_count']}")
    print(f"Paid revenue (EGP): {summary['paid_revenue']:.2f}")


if __name__ == "__main__":
    main()
