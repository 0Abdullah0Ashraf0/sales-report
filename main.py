"""Entry point for the SalesClean Report Generator command-line tool."""

import csv
import json
from pathlib import Path

from cleaning import clean_row
from reporting import build_summary
from validation import validate_row

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "sales_transactions.csv"
OUTPUT_DIR = BASE_DIR / "output"
REPORT_PATH = OUTPUT_DIR / "report.txt"
REJECTED_PATH = OUTPUT_DIR / "rejected_rows.csv"
CLEAN_JSON_PATH = OUTPUT_DIR / "clean_transactions.json"
REJECTED_HEADER = ["row_number", "transaction_id", "reason"]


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


def format_report_lines(summary):
    """Build the formatted text lines for the sales summary report."""
    largest_id, largest_value = summary["largest_paid_order"]
    top_name, top_value = summary["top_customer"]

    lines = [
        "SalesClean Revenue Report",
        "=========================",
        f"Rows read: {summary['rows_read']}",
        f"Valid rows: {summary['valid_count']}",
        f"Rejected rows: {summary['rejected_count']}",
        f"Paid transactions: {summary['paid_count']}",
        f"Paid revenue (EGP): {summary['paid_revenue']:.2f}",
        f"Average paid order (EGP): {summary['average_paid_order']:.2f}",
        f"Largest paid order: {largest_id} ({largest_value:.2f} EGP)",
        f"Top customer by paid revenue: {top_name} ({top_value:.2f} EGP)",
        f"Distinct customers (valid rows): {summary['distinct_customers']}",
        "",
        "Valid Rows by Status",
        "--------------------",
    ]
    for status in sorted(summary["counts_by_status"]):
        lines.append(f"{status}: {summary['counts_by_status'][status]}")

    lines.extend(["", "Paid Revenue by City (EGP)", "--------------------------"])
    for city in sorted(summary["revenue_by_city"]):
        lines.append(f"{city}: {summary['revenue_by_city'][city]:.2f}")

    lines.extend(["", "Paid Revenue by Month (EGP)", "---------------------------"])
    for month in sorted(summary["revenue_by_month"]):
        lines.append(f"{month}: {summary['revenue_by_month'][month]:.2f}")

    lines.extend(["", "Paid Revenue by Product (EGP)", "-----------------------------"])
    for product in sorted(summary["revenue_by_product"]):
        lines.append(f"{product}: {summary['revenue_by_product'][product]:.2f}")

    return lines


def write_report(summary, output_path):
    """Write the formatted text revenue report to output_path."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    report_text = "\n".join(format_report_lines(summary)) + "\n"
    output_path.write_text(report_text, encoding="utf-8")


def write_rejected(rejected_rows, output_path):
    """Write rejected transaction records with reasons to a CSV file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(REJECTED_HEADER)
        writer.writerows(rejected_rows)


def write_clean_json(valid_rows, output_path):
    """Write validated transaction rows as formatted JSON (indent 2, UTF-8)."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as json_file:
        json.dump(valid_rows, json_file, indent=2)
        json_file.write("\n")


def main():
    """Run the full sales cleaning, validation, summary and report generation flow."""
    try:
        raw_rows = load_rows(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: Input file not found at {DATA_PATH}")
        return

    valid_rows, rejected_rows = process_rows(raw_rows)
    summary = build_summary(len(raw_rows), valid_rows, rejected_rows)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_report(summary, REPORT_PATH)
    write_rejected(rejected_rows, REJECTED_PATH)
    write_clean_json(valid_rows, CLEAN_JSON_PATH)

    print(f"Rows read: {summary['rows_read']}")
    print(f"Valid rows: {summary['valid_count']}")
    print(f"Rejected rows: {summary['rejected_count']}")
    print(f"Paid transactions: {summary['paid_count']}")
    print(f"Paid revenue (EGP): {summary['paid_revenue']:.2f}")
    print(f"Average paid order (EGP): {summary['average_paid_order']:.2f}")


if __name__ == "__main__":
    main()
