"""Text and price cleaning helpers for raw sales transaction rows."""

CURRENCY_PREFIX = "EGP"


def clean_price_text(raw_price):
    """Remove the currency prefix and spaces from a raw price string."""
    cleaned = raw_price.strip()
    cleaned = cleaned.replace(CURRENCY_PREFIX, "").replace(CURRENCY_PREFIX.lower(), "")
    cleaned = cleaned.replace(" ", "")
    return cleaned.strip()


def clean_row(raw_row):
    """Return a new dictionary with normalized text and numeric-ready price fields."""
    return {
        "transaction_id": raw_row["transaction_id"].strip(),
        "date": raw_row["date"].strip(),
        "customer": raw_row["customer"].strip().title(),
        "city": raw_row["city"].strip().title(),
        "product": raw_row["product"].strip(),
        "quantity": raw_row["quantity"].strip(),
        "unit_price": clean_price_text(raw_row["unit_price"]),
        "status": raw_row["status"].strip().lower(),
    }
