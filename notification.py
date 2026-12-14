import event_bus

_broken = False

def set_broken(value):
    """Used only for testing requirement R4."""
    global _broken
    _broken = value

def on_order_placed(order):
    if _broken:
        raise RuntimeError("SMS service is down")
    print(f"SMS to {order['phone']}: Order {order['number']} "
          f"confirmed, total LKR {order['total']:,}")

def register():
    event_bus.subscribe("OrderPlaced", on_order_placed)