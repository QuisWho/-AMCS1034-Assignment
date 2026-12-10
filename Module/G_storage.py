import csv
from pathlib import Path
try:
    from .Order_Management import Order
except ImportError:
    from Order_Management import Order


BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CUSTOMERS_FILE = BASE_DIR / "customers.csv"
DEFAULT_ORDERS_FILE = BASE_DIR / "orders.csv"  # 为了方便管理，使用相对路径

FIELDNAMES = [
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
    """支持传入 Order/ExpressOrder 对象列表，或字典列表，统一写入 orders.csv"""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES, extrasaction="ignore")
        writer.writeheader()

        for item in orders:
            row = item.to_dict() if hasattr(item, "to_dict") else dict(item)

            if isinstance(row.get("services"), list):
                row["services"] = "|".join(row["services"])

            writer.writerow(row)


def load_orders(filename=DEFAULT_ORDERS_FILE):
    """读取 orders.csv 并还原基础数据类型，返回字典列表"""
    orders = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if not row.get("order_id"):
                    continue

                row["weight_kg"] = float(row["weight_kg"])
                row["express_fee"] = float(row.get("express_fee") or 0.0)

                raw_services = row.get("services", "").strip()
                row["services"] = [
                    s.strip() for s in raw_services.split("|") if s.strip()
                ]
                orders.append(row)

    except FileNotFoundError:
        return []

    return orders


def load_order_objects(filename=DEFAULT_ORDERS_FILE):
    """直接读取并还原成 Order / ExpressOrder 对象列表"""
    return [Order.from_dict(row) for row in load_orders(filename)]


def load_customer_map(filename=DEFAULT_CUSTOMERS_FILE):
    """从 customers.csv 读取 {customer_id: {'name': ..., 'contact': ...}} 用于界面显示名字"""
    customer_map = {}

    try:#
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                cid = row.get("id", "").strip()
                if cid:
                    customer_map[cid] = {
                        "name": row.get("name", "").strip(),
                        "contact": row.get("contact", "").strip(),
                    }
    except FileNotFoundError:
        return {}

    return customer_map


if __name__ == "__main__":
    # 独立测试：运行一次会自动生成测试用的 orders.csv
    try:
        from .Order_Management import ExpressOrder
    except ImportError:
        from Order_Management import ExpressOrder

    demo = [
        Order("O001", "C001", 3.5, ["Wash", "Dry"]),
        ExpressOrder("O002", "C002", 2.0, ["Wash", "Iron"], express_fee=10.0),
    ]
    save_orders(demo)
    restored = load_order_objects()
    for o in restored:
        print(o.get_order_id(), o.get_order_type(), o.get_services(), f"RM {o.get_total():.2f}")