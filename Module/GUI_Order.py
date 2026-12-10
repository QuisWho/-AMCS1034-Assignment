#Claude!
import tkinter as tk
from tkinter import ttk, messagebox
try:
    from .Order_Management import OrderManagement, Order, ExpressOrder, STATUS_FLOW
    from .C_storage import load_orders, save_orders
    from .G_storage import load_customer_map
    from .theme import apply_theme
    from .Setting_management import load_settings
except ImportError:
    from Order_Management import OrderManagement, Order, ExpressOrder, STATUS_FLOW
    from C_storage import load_orders, save_orders
    from G_storage import load_customer_map
    from theme import apply_theme
    from Setting_management import load_settings 


class OrderPage(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=15)
        apply_theme(self)
        self.build_form()
        self.build_actions()
        self.build_search()

        self.manager = OrderManagement()

        columns = ("id", "customer", "type", "weight", "status", "total")
        self.table = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.table.heading(col, text=col.title())     # 表头
        self.table.pack(fill="both", expand=True, padx=20, pady=20)
        for col in columns:
            self.table.heading(col, text=col.title())
            self.table.column(col, width=130, anchor="center")    # 新加：宽度和置中
        self.refresh_data()


    def refresh_data(self):
        """Reload customers and orders when the page is opened."""
        customer_map = load_customer_map()
        self.customer_box["values"] = tuple(customer_map.keys())

        self.manager.clear()
        for order in load_orders():
            self.manager.add_order(order)
        self.refresh_table()

    def refresh_table(self):
        for row in self.table.get_children():
            self.table.delete(row)

        keyword = self.search_entry.get().strip().upper()
        status = self.filter_box.get()

        orders = self.manager.get_all()
        if status != "All":
            orders = self.manager.find_by_status(status)

        for order in orders:
            if keyword not in order.get_customer_id():
                continue                              # 不符合，跳到下一张
            self.table.insert("", "end", values=(
                order.get_order_id(),
                order.get_customer_id(),
                order.get_order_type(),
                order.get_weight_kg(),
                order.get_status(),
                round(order.get_total(), 2),
            ))

    def build_actions(self):
        bar = ttk.Frame(self, padding=(20, 10, 20, 0))
        bar.pack(fill="x")
        ttk.Button(bar, text="Delete Selected", command=self.delete_selected).pack(side="left")
        ttk.Label(bar, text="New status:").pack(side="left", padx=(30, 5))
        self.status_box = ttk.Combobox(bar, values=STATUS_FLOW, state="readonly", width=12)
        self.status_box.current(0)                    # 一开始选第一个
        self.status_box.pack(side="left")
        ttk.Button(bar, text="Update Status", style="Primary.TButton", command=self.update_status).pack(side="left", padx=5)

    def get_selected_id(self):
        selected = self.table.selection()             # 被点选的那一行，没选就是空的
        if not selected:
            messagebox.showerror("Error", "Please select an order first")
            return None
        return self.table.item(selected[0])["values"][0]    # 那一行的第一栏：订单编号

    def delete_selected(self):
        order_id = self.get_selected_id()
        if order_id is None:
            return
        if not messagebox.askyesno("Confirm", f"Delete order {order_id}?"):
            return
        self.manager.delete_order(order_id)                                       
        save_orders(self.manager.get_all())
        self.refresh_table()

    def update_status(self):
        order_id = self.get_selected_id()
        if order_id is None:
            return
        order = self.manager.find_by_id(order_id)
        new_status = self.status_box.get()
        if order.set_status(new_status):                 
            save_orders(self.manager.get_all())
            self.refresh_table()
        else:
            messagebox.showerror("Error", "Invalid status")        

    def build_search(self):
        bar = ttk.Frame(self, padding=(20, 10, 20, 0))
        bar.pack(fill="x")
        ttk.Label(bar, text="Search Customer ID:").pack(side="left")
        self.search_entry = ttk.Entry(bar, width=12)
        self.search_entry.pack(side="left", padx=(5, 20))
        ttk.Label(bar, text="Status:").pack(side="left")
        self.filter_box = ttk.Combobox(bar, values=("All",) + STATUS_FLOW,
                                       state="readonly", width=12)
        self.filter_box.current(0)                    # 一开始选 "All"
        self.filter_box.pack(side="left", padx=5)
        ttk.Button(bar, text="Apply", command=self.refresh_table).pack(side="left", padx=5)
        ttk.Button(bar, text="Clear", command=self.clear_filter).pack(side="left")

    def clear_filter(self):
        self.search_entry.delete(0, tk.END)           
        self.filter_box.current(0)
        self.refresh_table()

    def build_form(self):
        row1 = ttk.Frame(self, padding=(20, 15, 20, 0))
        row1.pack(fill="x")
        ttk.Label(row1, text="Customer ID:").pack(side="left")
        self.customer_box = ttk.Combobox(
            row1,
            values=tuple(load_customer_map().keys()),
            state="readonly",#GPT说只能选择，不能随意输入
            width=12
        )
        self.customer_box.pack(side="left", padx=(5, 20))
        ttk.Label(row1, text="Weight (kg):").pack(side="left")
        self.weight_entry = ttk.Entry(row1, width=8)
        self.weight_entry.pack(side="left", padx=5)

        row2 = ttk.Frame(self, padding=(20, 10, 20, 0))
        row2.pack(fill="x")
        self.service_vars = {}                      # 服务名字 -> 勾选状态
        settings = load_settings()

        for service in settings:
            if service == "Express Fee":
                continue

            var = tk.BooleanVar()
            self.service_vars[service] = var
            ttk.Checkbutton(
                row2,
                text=service,
                variable=var
            ).pack(side="left", padx=5)

        self.express_var = tk.BooleanVar()
        ttk.Checkbutton(row2, text="Express", variable=self.express_var).pack(side="left", padx=20)
        ttk.Button(row2, text="Add Order", style="Primary.TButton", command=self.add_order).pack(side="left")

    def next_order_id(self):
        highest = 0
        for order in self.manager.get_all():
            number = int(order.get_order_id()[1:])       # "O003" 去掉 O，变成 3
            if number > highest:
                highest = number
        return f"O{highest + 1:03d}"                     # 3 位数，不够补 0

    def add_order(self):
        customer_id = self.customer_box.get().strip().upper()#for getting the customer id and make it upper case
        weight_text = self.weight_entry.get().strip()
        services = []
        for name, var in self.service_vars.items():
            if var.get():                                # 有勾的才放进来
                services.append(name)

        customer_map = load_customer_map()
        self.customer_box["values"] = tuple(customer_map.keys())

        if customer_id == "":
            messagebox.showerror("Error", "Please select a customer.")
            return

        if customer_id not in customer_map:
            messagebox.showerror(
                "Invalid Customer",
                "The selected Customer ID does not exist. Please select a registered customer."
            )
            return

        try:
            weight_kg = float(weight_text)                  
        except ValueError:
            messagebox.showerror("Error", "Weight must be a number")
            return
        if weight_kg <= 0:
            messagebox.showerror("Error","Weight must be greater than 0")
            return
        if weight_kg >= 500:
            messagebox.showinfo("?","what do you mean greater than 500kg")
            return
        if not 0 < weight_kg:
            messagebox.showerror("??","no nan.") 
            return
        
        if not services:                                 # 空的 list 就是没勾任何服务
            messagebox.showerror("Error", "Choose at least one service")
            return

        order_id = self.next_order_id()
        if self.express_var.get():
            order = ExpressOrder(order_id, customer_id, weight_kg, services)
        else:
            order = Order(order_id,customer_id,weight_kg,services)                     

        self.manager.add_order(order)
        save_orders(self.manager.get_all())
        self.refresh_table()

        self.customer_box.set("")                       # 清空顾客选择
        self.weight_entry.delete(0, tk.END)
        for var in self.service_vars.values():
            var.set(False)                               # 取消所有勾选
        self.express_var.set(False)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Service Assistant - Orders")
    root.geometry("900x500")

    app = OrderPage(root)
    app.pack(fill="both", expand=True)

    root.mainloop()