import event_bus

_points = {}   # private data of the Loyalty module

def on_order_placed(order):
    earned = order["total"] // 100      # 1 point per full LKR 100
    name = order["customer"]
    _points[name] = _points.get(name, 0) + earned

def get_points(customer):
    return _points.get(customer, 0)

def register():
    event_bus.subscribe("OrderPlaced", on_order_placed)