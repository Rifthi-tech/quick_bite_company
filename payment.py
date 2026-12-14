def charge(card_number, amount):
    """Pretend card check: cards starting with 4 are accepted."""
    return str(card_number).startswith("4")