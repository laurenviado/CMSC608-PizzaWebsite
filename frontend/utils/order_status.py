from datetime import datetime
from typing import Optional

# Optional: import your model if you're using type hints
# from .models import Order

def get_auto_status(order) -> str:
    """
    Automatically determine order status based on time elapsed.
    Works with SQLModel Order objects.
    """

    # protect final states (optional but recommended)
    if getattr(order, "order_status", None) in ["completed", "cancelled"]:
        return order.order_status

    created_at: Optional[datetime] = getattr(order, "created_at", None)
    order_type = (getattr(order, "order_type", "pickup") or "pickup").lower()

    if not created_at:
        return "placed"

    # ensure UTC consistency
    now = datetime.utcnow()
    elapsed_minutes = (now - created_at).total_seconds() / 60

    # pickup logic
    if order_type == "pickup":
        if elapsed_minutes < 2:
            return "placed"
        elif elapsed_minutes < 4:
            return "preparing"
        else:
            return "ready"

    # delivery logic
    if elapsed_minutes < 2:
        return "placed"
    elif elapsed_minutes < 4:
        return "preparing"
    elif elapsed_minutes < 6:
        return "out_for_delivery"
    else:
        return "delivered"
    
def is_active_order(order):
    status = get_auto_status(order)
    return status not in ["ready", "delivered"]