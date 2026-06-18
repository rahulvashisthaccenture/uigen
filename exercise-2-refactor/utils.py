"""Shared utility functions used across all services."""
from datetime import datetime
import re


def format_date(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%d")


def validate_email(email: str) -> bool:
    return bool(re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email))


def format_price(amount: float) -> str:
    return f"${amount:,.2f}"
