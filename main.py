import ordering
import notification
import loyalty

notification.register()
loyalty.register()

tests = [
    ("Nimal", "0771234567", ["kottu", "milk tea"], "4111222233334444"),
    ("Nimal", "0771234567", ["fried rice"],        "4111222233334444"),
    ("Amaya", "0719876543", ["pizza"],             "4555666677778888"),
    ("Kasun", "0761112233", ["kottu"],             "5123456789012345"),
    ("Amaya", "0719876543", ["milk tea"],          "4555666677778888"),
]

for number, (customer, phone, items, card) in enumerate(tests, start=1):
    print(f"\n--- Test order {number}: {customer} ---")
    if number == 5:
        notification.set_broken(True)   # R4: SMS service fails on purpose
    print(ordering.place_order(customer, phone, items, card))

print("\n--- Final loyalty points ---")
for name in ["Nimal", "Amaya", "Kasun"]:
    print(f"{name}: {loyalty.get_points(name)}")