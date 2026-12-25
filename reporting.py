"""Pure summary calculation functions for validated sales transactions."""

PAID_STATUS = "paid"
MONTH_SLICE_LENGTH = 7


def filter_paid_rows(valid_rows):
    """Return a list containing only the valid rows with status 'paid'."""
    return [row for row in valid_rows if row["status"] == PAID_STATUS]


def paid_revenue(valid_rows):
    """Return total revenue across all paid transactions, rounded to 2 decimals."""
    total = 0.0
    for row in filter_paid_rows(valid_rows):
        total += row["line_total"]
    return round(total, 2)


def average_paid_order(valid_rows):
    """Return the average order value across paid transactions, rounded to 2 decimals."""
    paid_rows = filter_paid_rows(valid_rows)
    if not paid_rows:
        return 0.0
    total = 0.0
    for row in paid_rows:
        total += row["line_total"]
    return round(total / len(paid_rows), 2)


def largest_paid_order(valid_rows):
    """Return a (transaction_id, line_total) tuple for the largest paid order."""
    best_id = None
    best_total = 0.0
    for row in filter_paid_rows(valid_rows):
        if best_id is None or row["line_total"] > best_total:
            best_id = row["transaction_id"]
            best_total = row["line_total"]
    return best_id, round(best_total, 2)


def revenue_by_key(valid_rows, field_name):
    """Aggregate paid revenue grouped by field_name (or 'month') in alphabetical order."""
    totals = {}
    for row in filter_paid_rows(valid_rows):
        if field_name == "month":
            key = row["date"][:MONTH_SLICE_LENGTH]
        else:
            key = row[field_name]
        totals[key] = totals.get(key, 0.0) + row["line_total"]
    return {key: round(totals[key], 2) for key in sorted(totals)}


def top_customer(valid_rows):
    """Return a (customer, paid_total) tuple for the highest-spending paid customer."""
    customer_totals = revenue_by_key(valid_rows, "customer")
    best_customer = None
    best_total = 0.0
    for customer, total in customer_totals.items():
        if best_customer is None or total > best_total:
            best_customer = customer
            best_total = total
    return best_customer, round(best_total, 2)


def distinct_customer_count(valid_rows):
    """Return the number of unique customers present among all valid rows."""
    customers = {row["customer"] for row in valid_rows}
    return len(customers)


def counts_by_status(valid_rows):
    """Return a dictionary counting valid rows for each transaction status."""
    counts = {}
    for row in valid_rows:
        status = row["status"]
        counts[status] = counts.get(status, 0) + 1
    return {status: counts[status] for status in sorted(counts)}


def build_summary(rows_read, valid_rows, rejected_rows):
    """Build a complete summary dictionary of all required sales figures."""
    paid_rows = filter_paid_rows(valid_rows)
    return {
        "rows_read": rows_read,
        "valid_count": len(valid_rows),
        "rejected_count": len(rejected_rows),
        "paid_count": len(paid_rows),
        "paid_revenue": paid_revenue(valid_rows),
        "average_paid_order": average_paid_order(valid_rows),
        "largest_paid_order": largest_paid_order(valid_rows),
        "top_customer": top_customer(valid_rows),
        "distinct_customers": distinct_customer_count(valid_rows),
        "counts_by_status": counts_by_status(valid_rows),
        "revenue_by_city": revenue_by_key(valid_rows, "city"),
        "revenue_by_month": revenue_by_key(valid_rows, "month"),
        "revenue_by_product": revenue_by_key(valid_rows, "product"),
    }
