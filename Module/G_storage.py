import csv

DEFAULT_FILENAME = "orders.csv"
FIELDNAMES = ["order_id", "customer_id", "weight_kg", "services", "status", "date"]


def save_orders(orders, filename=DEFAULT_FILENAME):
    """
    把订单字典列表写入 orders.csv。
    每个元素格式示例：
    {
        "order_id": "ORD-001",
        "customer_id": "C001",
        "weight_kg": 3.5,
        "services": ["Wash", "Iron"],
        "status": "Pending",
        "date": "2026-12-08"
    }
    """
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()

        for order in orders:
            # 复制一份再改，避免把外面正在使用的 list 改成字符串
            row = dict(order)

            if isinstance(row.get("services"), list):
                row["services"] = ";".join(row["services"])

            writer.writerow(row)


def load_orders(filename=DEFAULT_FILENAME):
    """从 orders.csv 读取订单，还原 weight_kg 为 float、services 为 list。"""
    orders = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                # 1. 把重量从字符串转回小数
                row["weight_kg"] = float(row["weight_kg"])

                # 2. 把 "Wash;Iron" 拆回 ["Wash", "Iron"]；如果是空字符串则给 []
                raw_services = row.get("services", "").strip()
                row["services"] = [s.strip() for s in raw_services.split(";") if s.strip()]

                orders.append(row)

    except FileNotFoundError:
        return []

    return orders


if __name__ == "__main__":
    # 独立测试：点运行后会自动生成 orders.csv 并打印还原后的数据类型
    sample_orders = [
        {
            "order_id": "ORD-001",
            "customer_id": "C001",
            "weight_kg": 3.5,
            "services": ["Wash", "Dry Clean"],
            "status": "Pending",
            "date": "2026-12-08",
        },
        {
            "order_id": "ORD-002",
            "customer_id": "C002",
            "weight_kg": 2.0,
            "services": ["Iron"],
            "status": "Completed",
            "date": "2026-12-08",
        },
    ]

    save_orders(sample_orders)
    loaded = load_orders()

    print("读取成功：", loaded)
    print("weight_kg 类型：", type(loaded[0]["weight_kg"]))  # 应为 <class 'float'>
    print("services 类型：", type(loaded[0]["services"]))    # 应为 <class 'list'>