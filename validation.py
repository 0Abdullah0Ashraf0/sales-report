"""Row validation and numeric conversion for cleaned sales transactions."""

VALID_STATUSES = {"paid", "pending", "refunded", "cancelled"}


def validate_row(row, seen_ids):
    """Validate a cleaned sales row against business rules and convert numbers.

    Returns a new dictionary with integer quantity, float unit_price and
    rounded line_total, or raises ValueError with a specific reason.
    """
    transaction_id = row["transaction_id"]
    customer = row["customer"]
    status = row["status"]

    if not customer:
        raise ValueError("missing customer")

    if status not in VALID_STATUSES:
        raise ValueError(f"unknown status: {status}")

    if transaction_id in seen_ids:
        raise ValueError(f"duplicate transaction_id: {transaction_id}")

    try:
        quantity = int(row["quantity"])
    except ValueError as error:
        raise ValueError(
            f"quantity is not a whole number: {row['quantity']}"
        ) from error

    if quantity <= 0:
        raise ValueError(f"quantity must be positive, got {quantity}")

    try:
        unit_price = float(row["unit_price"])
    except ValueError as error:
        raise ValueError(
            f"unit_price is not a valid number: {row['unit_price']}"
        ) from error

    if unit_price <= 0:
        raise ValueError(f"price must be positive, got {unit_price}")

    line_total = round(quantity * unit_price, 2)
    seen_ids.add(transaction_id)

    return {
        "transaction_id": transaction_id,
        "date": row["date"],
        "customer": customer,
        "city": row["city"],
        "product": row["product"],
        "quantity": quantity,
        "unit_price": unit_price,
        "status": status,
        "line_total": line_total,
    }
