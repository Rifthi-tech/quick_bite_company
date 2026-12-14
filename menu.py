_PRICES = {"kottu": 1200, "fried rice": 1000, "milk tea": 250}

def calculate_total(items):
    """Return the total price. Raises ValueError if an item is not on the menu."""
    total = 0
    for item in items:
        name = item.strip().lower()
        if name not in _PRICES:
            raise ValueError(f"Sorry, {item} is not on the menu")
        total += _PRICES[name]
    return total