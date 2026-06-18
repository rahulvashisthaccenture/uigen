"""Tests for all three services — must pass before and after refactor."""
from datetime import datetime
from user_service import create_user, user_summary
from order_service import create_order, order_receipt
from report_service import generate_report, report_summary

DT = datetime(2024, 3, 15)


# user_service tests
def test_create_user():
    u = create_user("Alice", "alice@example.com", DT)
    assert u == {"name": "Alice", "email": "alice@example.com", "created_at": "2024-03-15"}

def test_create_user_bad_email():
    import pytest
    with pytest.raises(ValueError):
        create_user("Bob", "not-an-email", DT)

def test_user_summary():
    assert user_summary("Alice", 1500.5) == "User Alice has a balance of $1,500.50."


# order_service tests
def test_create_order():
    o = create_order(42, 99.99, DT)
    assert o == {"order_id": 42, "amount": "$99.99", "placed_at": "2024-03-15"}

def test_order_receipt():
    assert order_receipt(7, 250.0) == "Order #7: $250.00"


# report_service tests
def test_generate_report():
    r = generate_report("Q1", 5000.0, DT, "cfo@corp.com")
    assert r["total"] == "$5,000.00"
    assert r["contact_valid"] is True
    assert r["generated_at"] == "2024-03-15"

def test_report_summary():
    assert report_summary("Q1", 5000.0) == "Report 'Q1' total: $5,000.00"
