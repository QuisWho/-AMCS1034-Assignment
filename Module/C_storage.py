#Claude help
from Order_Management import Order, ExpressOrder
import csv

FIELDS = ["order_type", "order_id", "customer_name", "weight_kg",
          "services", "status", "date", "express_fee"]

def save_orders(orders, filename="orders.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:#with open(...) as f：打开文件，用完自动关上。不用自己写 close()
        writer = csv.DictWriter(f, fieldnames=FIELDS)#DictWriter：csv 库里专门写 dict 的工具。
        writer.writeheader()#writeheader() 写第一行栏位名，writerow() 写一行。
        for order in orders:
            writer.writerow(order.to_dict())

    
def load_orders(filename="orders.csv"):
    orders = []
    try:
        with open(filename, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:                                 # 一行一行读
                services = row["services"].split("|")          # "Wash|Dry" 变回 list
                weight = float(row["weight_kg"])               # 文字变数字
                if row["order_type"] == "Express":
                    order = ExpressOrder(row["order_id"], row["customer_name"], weight,
                                         services, float(row["express_fee"]),
                                         status=row["status"], date=row["date"])
                else:
                    order = Order(row["order_id"], row["customer_name"], weight,
                                  services, status=row["status"], date=row["date"])
                orders.append(order)                           # 和 if 对齐，两种都会放进去
    except FileNotFoundError:
        pass                                                   # 第一次运行，还没有文件
    return orders


if __name__ == "__main__":
    loaded = load_orders()
    for order in loaded:
        print(order.get_order_id(), order.to_dict()["status"], order.get_total({"Wash": 3, "Dry": 2}))