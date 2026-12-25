"""Self-check script verifying computed figures against the hand-calculated answer key."""

from cleaning import clean_row
from main import DATA_PATH, load_rows, process_rows
from reporting import build_summary

EXPECTED_ROWS_READ = 15
EXPECTED_VALID_COUNT = 9
EXPECTED_REJECTED_COUNT = 6
EXPECTED_PAID_COUNT = 6
EXPECTED_PAID_REVENUE = 11921.50
EXPECTED_AVERAGE_PAID_ORDER = 1986.92
EXPECTED_LARGEST_PAID_ORDER = ("T009", 6401.00)
EXPECTED_TOP_CUSTOMER = ("Ahmed", 6401.00)
EXPECTED_DISTINCT_CUSTOMERS = 7
EXPECTED_COUNTS_BY_STATUS = {
    "cancelled": 1,
    "paid": 6,
    "pending": 1,
    "refunded": 1,
}
EXPECTED_REVENUE_BY_CITY = {
    "Alexandria": 3200.50,
    "Cairo": 1200.00,
    "Giza": 7521.00,
}
EXPECTED_REVENUE_BY_MONTH = {
    "2024-03": 10721.50,
    "2024-04": 1200.00,
}
EXPECTED_REVENUE_BY_PRODUCT = {
    "Headset": 300.00,
    "Keyboard": 1800.00,
    "Monitor": 9601.50,
    "Mouse": 220.00,
}
EXPECTED_REJECTED_ROW_NUMBERS = [5, 6, 7, 10, 14, 15]
EXPECTED_REJECTED_IDS = ["T005", "T006", "T007", "T010", "T014", "T003"]


def run_checks():
    """Run project functions on the sample CSV and print True/False for each check."""
    raw_rows = load_rows(DATA_PATH)
    sample_raw = dict(raw_rows[1])
    sample_cleaned = clean_row(raw_rows[1])

    valid_rows, rejected_rows = process_rows(raw_rows)
    summary = build_summary(len(raw_rows), valid_rows, rejected_rows)

    rejected_row_numbers = [record[0] for record in rejected_rows]
    rejected_ids = [record[1] for record in rejected_rows]

    city_total = round(sum(summary["revenue_by_city"].values()), 2)
    month_total = round(sum(summary["revenue_by_month"].values()), 2)
    product_total = round(sum(summary["revenue_by_product"].values()), 2)

    checks = [
        ("Rows read (15)", summary["rows_read"] == EXPECTED_ROWS_READ),
        ("Valid rows (9)", summary["valid_count"] == EXPECTED_VALID_COUNT),
        ("Rejected rows (6)", summary["rejected_count"] == EXPECTED_REJECTED_COUNT),
        (
            "Valid + rejected equals rows read",
            summary["valid_count"] + summary["rejected_count"] == summary["rows_read"],
        ),
        ("Paid transactions (6)", summary["paid_count"] == EXPECTED_PAID_COUNT),
        ("Paid revenue (11921.50)", summary["paid_revenue"] == EXPECTED_PAID_REVENUE),
        (
            "Average paid order (1986.92)",
            summary["average_paid_order"] == EXPECTED_AVERAGE_PAID_ORDER,
        ),
        (
            "Largest paid order (T009, 6401.00)",
            summary["largest_paid_order"] == EXPECTED_LARGEST_PAID_ORDER,
        ),
        (
            "Top customer (Ahmed, 6401.00)",
            summary["top_customer"] == EXPECTED_TOP_CUSTOMER,
        ),
        (
            "Distinct customers among valid rows (7)",
            summary["distinct_customers"] == EXPECTED_DISTINCT_CUSTOMERS,
        ),
        (
            "Valid rows by status",
            summary["counts_by_status"] == EXPECTED_COUNTS_BY_STATUS,
        ),
        (
            "Paid revenue by city",
            summary["revenue_by_city"] == EXPECTED_REVENUE_BY_CITY,
        ),
        (
            "City breakdown sums to paid revenue",
            city_total == EXPECTED_PAID_REVENUE,
        ),
        (
            "Paid revenue by month",
            summary["revenue_by_month"] == EXPECTED_REVENUE_BY_MONTH,
        ),
        (
            "Month breakdown sums to paid revenue",
            month_total == EXPECTED_PAID_REVENUE,
        ),
        (
            "Paid revenue by product",
            summary["revenue_by_product"] == EXPECTED_REVENUE_BY_PRODUCT,
        ),
        (
            "Product breakdown sums to paid revenue",
            product_total == EXPECTED_PAID_REVENUE,
        ),
        (
            "Rejected row numbers ([5, 6, 7, 10, 14, 15])",
            rejected_row_numbers == EXPECTED_REJECTED_ROW_NUMBERS,
        ),
        (
            "Rejected transaction IDs",
            rejected_ids == EXPECTED_REJECTED_IDS,
        ),
        (
            "Row cleaning normalizes T002 without mutating input",
            (
                raw_rows[1] == sample_raw
                and sample_cleaned["customer"] == "Karim"
                and sample_cleaned["city"] == "Giza"
                and sample_cleaned["unit_price"] == "220"
                and sample_cleaned["status"] == "paid"
            ),
        ),
    ]

    for label, passed in checks:
        print(f"{label}: {passed}")


if __name__ == "__main__":
    run_checks()
