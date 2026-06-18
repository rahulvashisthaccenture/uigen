"""Report service."""
from datetime import datetime
from utils import format_date, validate_email, format_price


def generate_report(title: str, amount: float, generated_at: datetime, contact: str) -> dict:
    return {
        "title": title,
        "total": format_price(amount),
        "generated_at": format_date(generated_at),
        "contact_valid": validate_email(contact),
    }


def report_summary(title: str, amount: float) -> str:
    return f"Report '{title}' total: {format_price(amount)}"
