#Claude teaching

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class Order:
    def __init__(self, order_id, customer_name, weight_kg, services):
        self._order_id = order_id
        self._customer_name = customer_name
        self._weight_kg = weight_kg
        self._services = services
        # store customer_name, weight_kg and services the same way
        self._status = "Pending"
        self._date = datetime.now().strftime("%Y-%m-%d")

    def get_order_id(self):
        return self._order_id

    def get_total(self, prices):
        total = 0
        
        for service in self._services:
            total += prices[service]
        return total * self._weight_kg
        # add up the price of each chosen service, multiplied by the weight
    def to_dict(self):
        return {
            "order_type": "Standard",
            "order_id": self._order_id,
            "customer_name": self._customer_name,
            "weight_kg": self._weight_kg,
            "services": "|".join(self._services),   # list 变成 "Wash|Dry"
            "status": self._status,
            "date": self._date,
            "express_fee": 0.0,
            }


def add_order():
    name = name_entry.get().strip()
    weight = weight_entry.get().strip()

    if name == "":
        messagebox.showerror("Error", "Name cannot be empty")
        return
   
    if weight == "":
        messagebox.showerror("Error","Weight cannot be empty")
        return

    try:
        weight_kg = float(weight)          # 试着转成数字
    except ValueError:                     # 转不了，Python 会丢出 ValueError
        messagebox.showerror("Error", "Weight must be a number")
        return

    if weight_kg <= 0:
        messagebox.showerror("Error", "Weight must be greater than 0")
        return

    print(name, weight_kg)
    name_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)


root = tk.Tk()
root.title("Demo")
root.geometry("480x270")

style = ttk.Style()
style.theme_use("clam")                       # 换主题
style.configure("TLabel", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 11), padding=6)

frame = ttk.Frame(root, padding=20)           # 外面留空白
frame.pack(fill="both", expand=True)

ttk.Label(frame, text="Customer name:").pack(anchor="w")
name_entry = ttk.Entry(frame, font=("Segoe UI", 11))
name_entry.pack(fill="x", pady=(5, 15))
ttk.Label(frame,text="Weight:").pack(anchor="w")
weight_entry = ttk.Entry(frame,font=("Segoe UI",11))
weight_entry.pack(fill='x',pady=(5,15))
ttk.Button(frame, text="Add", command=add_order).pack()
root.mainloop()


class OrderManagement:
    def __init__(self):
        self._orders = []
        
    
    def add_order(self,order):
        self._orders.append(order)

    def get_all(self):
        return self._orders

    def find_by_id(self,order_id):
       for order in self._orders:
           if order.get_order_id() == order_id:
               return order
       return None
        
    def delete_order(self,order_ID):
        order = self.find_by_id(order_ID)
        if order is None:
            return False
        self._orders.remove(order)
        return True

class ExpressOrder(Order):
    def __init__(self, order_id, customer_name, weight_kg, services, express_fee=10.0):
        super().__init__(order_id,customer_name,weight_kg,services)          # 把 Order 需要的那四样交给爸爸
        self._express_fee = express_fee   # 这个是急件才有的新资料

    def get_total(self, prices):
        base = super().get_total(prices)  # 先拿爸爸算出来的普通总价
        return self._express_fee + base                   # 加上急件费
    
    def to_dict(self):
        return {
            "order_type": "Standard",
            "order_id": self._order_id,
            "customer_name": self._customer_name,
            "weight_kg": self._weight_kg,
            "services": "|".join(self._services),   # list 变成 "Wash|Dry"
            "status": self._status,
            "date": self._date,
            "express_fee": 0.0,
            }


if __name__ == "__main__":
    prices = {"Wash": 3, "Dry": 2}
    manager = OrderManagement()
    # ……你原本的测试放在这里，每一行都缩进 4 格
    express = ExpressOrder
    manager = OrderManagement
    prices = 3
    print(isinstance(express, Order))      # True
    manager.add_order(express)
    print(manager.find_by_id("O003").get_total(prices))   # 16.0