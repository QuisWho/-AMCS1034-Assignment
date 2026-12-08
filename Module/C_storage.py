#csv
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

if __name__ == "__main__":
    # 测试代码写在这里
    orders = [Order("O001", "Alex", 3.5, ["Wash", "Dry"]),
              ExpressOrder("O002", "Mei", 2.0, ["Wash"])]
    save_orders(orders)