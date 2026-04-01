from datetime import datetime


def get_auto_status(order):
    created_at = order.get("created_at")
    order_type = (order.get("order_type") or "pickup").lower()

    if not created_at:
        return "placed"

    if isinstance(created_at, str):
        created_at = datetime.fromisoformat(created_at)

    elapsed_minutes = (datetime.now() - created_at).total_seconds() / 60

    if order_type == "pickup":
        if elapsed_minutes < 2:
            return "placed"
        elif elapsed_minutes < 4:
            return "preparing"
        else:
            return "ready"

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