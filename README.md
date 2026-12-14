# QuickBite

A small food ordering program built as a **modular monolith** in Python.
Made for Scalable Application Design, Development and Testing.

QuickBite is a food ordering start-up in Colombo. Customers choose items from a menu, pay by card, get an SMS confirmation and collect loyalty points.

## Modules

| File | Job |
|---|---|
| `menu.py` | Menu prices and order totals. Refuses items that are not on the menu. |
| `payment.py` | Pretend card check. Cards starting with 4 are accepted. |
| `ordering.py` | Places orders, numbers them and announces the `OrderPlaced` event. |
| `notification.py` | Listens to `OrderPlaced` and prints the SMS. |
| `loyalty.py` | Listens to `OrderPlaced` and adds 1 point for every full LKR 100. |
| `event_bus.py` | Simple in-memory event bus (a list of listeners per event). |
| `main.py` | Runs the five test orders and prints the final loyalty points. |

## How it works

- Modules talk to each other only through public functions. No module reads another module's data.
- After saving an order, Ordering publishes an `OrderPlaced` event. Notification and Loyalty react to it. Ordering never calls them directly.
- The event bus catches errors from each listener. If the SMS service fails, the order is still placed and the loyalty points are still added.

See `modular_monolith_diagram.drawio.png` for the component diagram and `ADR_modular_monolith_ for_QuickBite.docx` for the architecture decision record.

## Business rules

- Menu: Kottu LKR 1,200, Fried rice LKR 1,000, Milk tea LKR 250.
- Cards starting with 4 are accepted. All others give "Payment declined".
- Only successful orders get a number (1, 2, 3 ...).
- Loyalty: 1 point for every full LKR 100 spent.

## How to run

You need Python 3.8 or newer. No other packages are needed.

```
python main.py
```

On Mac or Linux, use `python3 main.py` if `python` does not work.

## Expected output

The program runs five test orders:

1. Nimal orders kottu and milk tea: Order 1 placed, LKR 1,450, SMS sent.
2. Nimal orders fried rice: Order 2 placed, LKR 1,000, SMS sent.
3. Amaya orders pizza: "Sorry, pizza is not on the menu".
4. Kasun pays with a card starting with 5: "Payment declined".
5. Amaya orders milk tea while the SMS service is broken: Order 3 placed, a warning about the SMS, no crash.

Final loyalty points: **Nimal 24, Amaya 2, Kasun 0**.

A screenshot of a test run is in `test_run.png`.

## Files

```
event_bus.py   menu.py   payment.py   ordering.py
notification.py   loyalty.py   main.py
modular_monolith_diagram.drawio.png    ADR_modular_monolith_ for_QuickBite.docx    test_run.png
```
