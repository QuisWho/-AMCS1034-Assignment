
import csv
from pathlib import Path

try:
    from .Order_Management import Order, OrderManagement
except ImportError:
    from Order_Management import Order, OrderManagement

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_ORDERS_FILE = BASE_DIR / "orders.csv"

FIELDS = [
    "order_type",
    "order_id",
    "customer_id",
    "weight_kg",
    "services",
    "status",
    "date",
    "express_fee",
    "service_prices"
]


def save_orders(orders, filename=DEFAULT_ORDERS_FILE):
    with open(
        filename, "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for order in orders:
            writer.writerow(order.to_dict())


def load_orders(filename=DEFAULT_ORDERS_FILE):
    orders = []

    try:
        with open(
            filename, "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                order = Order.from_dict(row)
                orders.append(order)

    except FileNotFoundError:
        pass

    return orders


if __name__ == '__main__':
    manager = OrderManagement()

    # Load old orders
    for order in load_orders():
        manager.add_order(order)

    # Create a new order using current Settings
    new_order = Order(
        "O002",
        "C002",
        3.5,
        ["Wash", "Dry"]
    )

    manager.add_order(new_order)

    # Display order totals
    for order in manager.get_all():
        print(
            order.get_order_id(),
            order.get_total()
        )

    # Save all orders
    save_orders(manager.get_all())

    # Load again
    loaded_orders = load_orders()

    print("\nAfter loading CSV:")

    for order in loaded_orders:
        print(
            order.get_order_id(),
            order.get_total()
        )
