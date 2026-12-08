
import csv

try:
    from .Order_Management import Order, ExpressOrder
except ImportError:
    from Order_Management import Order, ExpressOrder


FIELDS = [
    "order_type",
    "order_id",
    "customer_id",
    "weight_kg",
    "services",
    "status",
    "date",
    "express_fee"
]


def save_orders(orders, filename="orders.csv"):
    with open(
        filename, "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()

        for order in orders:
            writer.writerow(order.to_dict())


def load_orders(filename="orders.csv"):
    orders = []

    try:
        with open(
            filename, "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                services = row["services"].split("|")
                weight = float(row["weight_kg"])

                if row["order_type"] == "Express":
                    order = ExpressOrder(
                        row["order_id"],
                        row["customer_id"],
                        weight,
                        services,
                        float(row["express_fee"]),
                        status=row["status"],
                        date=row["date"]
                    )

                else:
                    order = Order(
                        row["order_id"],
                        row["customer_id"],
                        weight,
                        services,
                        status=row["status"],
                        date=row["date"]
                    )

                orders.append(order)

    except FileNotFoundError:
        pass

    return orders
