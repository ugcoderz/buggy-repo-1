"""
Application entry point.
"""

from backend.app.api import calculate_order_totals


def is_eligible_for_discount(user):
    return user.get("is_premium", False) and user.get("orders_count", 0) > 100
