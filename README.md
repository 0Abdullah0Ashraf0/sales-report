# SalesClean Report Generator

SalesClean Report Generator is a pure-Python command-line tool built following AMIT's guided instruction (Course 1: Python Programming & Data Wrangling Foundations) using only the Python standard library (`csv`, `json`, and `pathlib`). It reads a messy monthly sales CSV without modifying the raw input file, normalizes text and currency fields, validates every row against explicit business rules, logs rejected rows with clear reasons, and writes a verified revenue summary report, a rejected-rows CSV, and a clean JSON export.

## How to Run

Make sure Python 3.12 is active, then run the tool from inside the `sales_report` folder:

```bash
python main.py
```

You can also run it from the parent folder with identical results:

```bash
python sales_report/main.py
```

To verify every computed figure against the hand-calculated answer key:

```bash
python checks.py
```

## Project Structure

```text
sales_report/
├── README.md
├── main.py
├── cleaning.py
├── validation.py
├── reporting.py
├── checks.py
├── .gitignore
├── data/
│   └── sales_transactions.csv
└── output/
    ├── report.txt
    ├── rejected_rows.csv
    └── clean_transactions.json
```

## Cleaning and Validation Rules

Each row is cleaned into a new dictionary before validation (leaving `data/sales_transactions.csv` untouched): all text fields are stripped, `customer` and `city` are title-cased, `status` is lower-cased, and `unit_price` has `EGP` and spaces removed.

A row is rejected and written to `output/rejected_rows.csv` (without stopping the run) if any rule fails:

- `customer` is empty (`missing customer`).
- `status` is not one of `paid`, `pending`, `refunded`, or `cancelled`.
- `transaction_id` was already accepted earlier in the file (tracked with a `set`).
- `quantity` cannot be converted to an integer or is not greater than `0`.
- `unit_price` cannot be converted to a float or is not greater than `0`.

## Expected Key Figures

- **Rows read:** 15
- **Valid rows:** 9 (`paid`: 6, `refunded`: 1, `pending`: 1, `cancelled`: 1)
- **Rejected rows:** 6 (rows 5, 6, 7, 10, 14, and 15)
- **Paid transactions:** 6
- **Paid revenue (EGP):** 11921.50
- **Average paid order (EGP):** 1986.92
- **Largest paid order:** T009 (6401.00 EGP)
- **Top customer by paid revenue:** Ahmed (6401.00 EGP)
- **Distinct customers (valid rows):** 7
- **Paid revenue by city (EGP):** Alexandria 3200.50, Cairo 1200.00, Giza 7521.00
- **Paid revenue by month (EGP):** 2024-03 10721.50, 2024-04 1200.00
- **Paid revenue by product (EGP):** Headset 300.00, Keyboard 1800.00, Monitor 9601.50, Mouse 220.00

## Hand Calculation of Paid Revenue

Only the 6 valid `paid` transactions contribute to revenue: `T001` (2 × 450.00 = 900.00) + `T002` (1 × 220.00 = 220.00) + `T003` (1 × 3200.50 = 3200.50) + `T009` (2 × 3200.50 = 6401.00) + `T011` (1 × 300.00 = 300.00) + `T013` (2 × 450.00 = 900.00) = **11921.50 EGP**.
Dividing 11921.50 by 6 paid transactions gives an average paid order value of **1986.92 EGP** (rounded to 2 decimals).
Valid non-paid rows (`T004` refunded 1350.00, `T008` pending 1200.00, and `T012` cancelled 1100.00) are included in `output/clean_transactions.json` and status counts, but excluded from paid revenue.

## Notes on Data and AI Use

- **Synthetic data:** All names, transactions, and figures in `data/sales_transactions.csv` are completely synthetic training data; no real customer information, company data, or secrets are included.
- **AI assistant use:** An AI coding assistant was used with the synthetic sample data only to review module structure, docstrings, and edge-case checks, and every output was verified by running `python main.py`, `python checks.py`, and manual comparison against the hand-calculated answer key.
