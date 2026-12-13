from typing import Dict, Any

ORDERS = {
    "A123": {
        "status": "shipped",
        "item": "Wireless Headphones",
        "eta": "2026-12-15",
        "tracking": "TRK998877"
    },
    "B456": {
        "status": "processing",
        "item": "Mechanical Keyboard",
        "eta": "2026-12-18",
        "tracking": None
    },
    "C789": {
        "status": "delivered",
        "item": "USB-C Hub",
        "eta": "2026-12-08",
        "tracking": "TRK112233"
    },
    "D012": {
        "status": "cancelled",
        "item": "Laptop Stand",
        "eta": None,
        "tracking": None
    },
    "E345": {
        "status": "shipped",
        "item": "Monitor Arm",
        "eta": "2026-12-14",
        "tracking": "TRK445566"
    },
    "F678": {
        "status": "pending_payment",
        "item": "Webcam 4K",
        "eta": None,
        "tracking": None
    },
}


def lookup_order_status(order_id: str) -> Dict[str, Any]:
    """Look up the current shipping status of an order by its ID."""
    order_id = str(order_id).strip().upper()
    order = ORDERS.get(order_id)

    if not order:
        return {
            "order_id": order_id,
            "error": "Order not found"
        }

    return {
        "order_id": order_id,
        "status": order["status"],
        "item": order["item"],
        "eta": order["eta"],
        "tracking": order["tracking"]
    }
