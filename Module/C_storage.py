
import csv

try:
    from .Order_Management import Order, ExpressOrder,OrderManagement
except ImportError:
    from Order_Management import Order, ExpressOrder,OrderManagement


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
if __name__ == '__main__':
    manager = OrderManagement()
    manager.add_order(Order("O001", "C001", 3.5, ["Wash", "Dry"]))
    manager.add_order(ExpressOrder("O002", "C002", 2.0, ["Wash"]))
    print(manager.find_by_id("O001").get_total())              # (5+3) x 3.5 = 28.0
    print(manager.find_by_id("O002").get_total())              # 5 x 2 + 10 = 20.0
    print(len(manager.find_by_status("Pending")))              # 2
    order = manager.find_by_id("O001")
    print(order.set_status("Washing"), order.set_status("Nope"))   # True False
    save_orders(manager.get_all())
    print(len(load_orders()))                                  # 2