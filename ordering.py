import menu
import payment
import event_bus

_orders = []          # private data of the Ordering module
_next_number = 1

def place_order(customer, phone, items, card):
    global _next_number

    try:
        total = menu.calculate_total(items)
    except ValueError as error:
        return str(error)

    if not payment.charge(card, total):
        return "Payment declined"

    order = {"number": _next_number, "customer": customer,
             "phone": phone, "items": items, "total": total}
    _next_number += 1
    _orders.append(order)                       # save the order

    event_bus.publish("OrderPlaced", dict(order))   # announce, no direct calls
    return f"Order {order['number']} placed, LKR {total:,}"