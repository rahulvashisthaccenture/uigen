"""User service."""
from datetime import datetime
from utils import format_date, validate_email, format_price


def create_user(name: str, email: str, created_at: datetime) -> dict:
    if not validate_email(email):
        raise ValueError(f"Invalid email: {email}")
    return {
        "name": name,
        "email": email,
        "created_at": format_date(created_at),
    }


def user_summary(name: str, balance: float) -> str:
    return f"User {name} has a balance of {format_price(balance)}."
