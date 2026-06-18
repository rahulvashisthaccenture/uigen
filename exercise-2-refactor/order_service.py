"""Order service."""
from datetime import datetime
from utils import format_date, format_price


def create_order(order_id: int, amount: float, placed_at: datetime) -> dict:
    return {
        "order_id": order_id,
        "amount": format_price(amount),
        "placed_at": format_date(placed_at),
    }


def order_receipt(order_id: int, amount: float) -> str:
    return f"Order #{order_id}: {format_price(amount)}"
