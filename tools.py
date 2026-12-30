
import json
from pathlib import Path


def lookup_order_status(order_id: str) -> dict:
    """Find customer order details using its order ID."""

    file_path = Path(__file__).parent / "orders.json"

    with open(file_path, "r", encoding="utf-8") as file:
        orders = json.load(file)

    order = orders.get(order_id.upper())

    if order is None:
        return {
            "success": False,
            "message": f"Order {order_id} was not found."
        }

    return {
        "success": True,
        "order_id": order_id.upper(),
        **order
    }
