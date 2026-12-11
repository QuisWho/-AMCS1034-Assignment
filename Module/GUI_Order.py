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
        super().__init__(parent, padding=20)
        apply_theme(self)
        style = ttk.Style(self)
        style.configure("OrderContent.TFrame", background="#FFFFFF")
        style.configure("OrderCard.TCheckbutton", background="#FFFFFF")
        style.map(
            "OrderCard.TCheckbutton",
            background=[("active", "#FFFFFF")]
        )

        self.manager = OrderManagement()
        self.build_form()

        records_card = ttk.Frame(self, style="Card.TFrame", padding=15)
        records_card.pack(fill="both", expand=True, pady=(12, 0))
        ttk.Label(
            records_card,
            text="Order records",
            style="Card.TLabel",
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", pady=(0, 10))
        self.build_search(records_card)
        self.build_actions(records_card)

        columns = ("id", "customer", "type", "weight", "status", "total")
        table_frame = ttk.Frame(records_card, style="OrderContent.TFrame")
        table_frame.pack(fill="both", expand=True, pady=(10, 0))
        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )
        headings = {
            "id": ("Order ID", 100),
            "customer": ("Customer ID", 110),
            "type": ("Type", 90),
            "weight": ("Weight (kg)", 110),
            "status": ("Status", 110),
            "total": ("Total", 100),
        }
        for col, (heading, width) in headings.items():
            self.table.heading(col, text=heading)
            self.table.column(col, width=width, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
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
                continue    # 不符合，跳到下一张
            self.table.insert("", "end", values=(
                order.get_order_id(),
                order.get_customer_id(),
                order.get_order_type(),
                order.get_weight_kg(),
                order.get_status(),
                round(order.get_total(), 2),
            ))

    def build_actions(self, parent):
        bar = ttk.Frame(parent, style="OrderContent.TFrame")
        bar.pack(fill="x")
        ttk.Label(
            bar,
            text="Selected order:",
            style="Card.TLabel"
        ).pack(side="left", padx=(0, 10))
        ttk.Label(bar, text="Change status to:", style="Card.TLabel").pack(side="left")
        self.status_box = ttk.Combobox(bar, values=STATUS_FLOW, state="readonly", width=12)
        self.status_box.current(0)
        self.status_box.pack(side="left", padx=(6, 5))
        ttk.Button(
            bar,
            text="Update Status",
            style="Primary.TButton",
            command=self.update_status
        ).pack(side="left")
        ttk.Button(
            bar,
            text="Delete Selected",
            style="Delete.TButton",
            command=self.delete_selected
        ).pack(side="right")

    def get_selected_id(self):
        selected = self.table.selection()  # 被点选的那一行，没选就是空的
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

    def build_search(self, parent):
        bar = ttk.Frame(parent, style="OrderContent.TFrame")
        bar.pack(fill="x", pady=(0, 10))
        ttk.Label(bar, text="Search customer:", style="Card.TLabel").pack(side="left")
        self.search_entry = ttk.Entry(bar, width=16)
        self.search_entry.pack(side="left", padx=(6, 16))
        ttk.Label(bar, text="Status:", style="Card.TLabel").pack(side="left")
        self.filter_box = ttk.Combobox(bar, values=("All",) + STATUS_FLOW,
                                       state="readonly", width=12)
        self.filter_box.current(0)
        self.filter_box.pack(side="left", padx=(6, 10))
        ttk.Button(bar, text="Apply Filters", command=self.refresh_table).pack(side="left")
        ttk.Button(bar, text="Clear", command=self.clear_filter).pack(side="left", padx=(5, 0))

    def clear_filter(self):
        self.search_entry.delete(0, tk.END)           
        self.filter_box.current(0)
        self.refresh_table()

    def build_form(self):
        card = ttk.Frame(self, style="Card.TFrame", padding=15)
        card.pack(fill="x")
        ttk.Label(
            card,
            text="Create a new order",
            style="Card.TLabel",
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", pady=(0, 10))

        fields = ttk.Frame(card, style="OrderContent.TFrame")
        fields.pack(fill="x")
        ttk.Label(fields, text="Customer ID:", style="Card.TLabel").pack(side="left")
        self.customer_box = ttk.Combobox(
            fields,
            values=tuple(load_customer_map().keys()),
            state="readonly",#GPT说只能选择，不能随意输入
            width=16
        )
        self.customer_box.pack(side="left", padx=(6, 20))
        ttk.Label(fields, text="Weight (kg):", style="Card.TLabel").pack(side="left")
        self.weight_entry = ttk.Entry(fields, width=10)
        self.weight_entry.pack(side="left", padx=(6, 0))

        services_row = ttk.Frame(card, style="OrderContent.TFrame")
        services_row.pack(fill="x", pady=(12, 0))
        ttk.Label(services_row, text="Services:", style="Card.TLabel").grid(
            row=0, column=0, sticky="nw", padx=(0, 10)
        )
        services_frame = ttk.Frame(services_row, style="OrderContent.TFrame")
        services_frame.grid(row=0, column=1, sticky="w")
        self.service_vars = {} # 服务名字 -> 勾选状态
        settings = load_settings()

        service_index = 0
        for service in settings:
            if service == "Express Fee":
                continue

            var = tk.BooleanVar()#booleanVar() 用于存储布尔值，表示服务是否被选中
            self.service_vars[service] = var
            ttk.Checkbutton(
                services_frame,
                text=service,
                variable=var,
                style="OrderCard.TCheckbutton"
            ).grid(
                row=service_index // 4,
                column=service_index % 4,
                sticky="w",
                padx=(0, 15),
                pady=2
            )
            service_index += 1

        options_row = ttk.Frame(card, style="OrderContent.TFrame")
        options_row.pack(fill="x", pady=(10, 0))
        self.express_var = tk.BooleanVar()
        ttk.Checkbutton(
            options_row,
            text="Express delivery",
            variable=self.express_var,
            style="OrderCard.TCheckbutton"
        ).pack(side="left")
        ttk.Button(
            options_row,
            text="Add Order",
            style="Primary.TButton",
            command=self.add_order
        ).pack(side="right")

    def next_order_id(self):
        highest = 0
        for order in self.manager.get_all():
            number = int(order.get_order_id()[1:]) # "O003" 去掉 O，变成 3
            if number > highest:
                highest = number
        return f"O{highest + 1:03d}"    # 3 位数，不够补 0

    def add_order(self):
        customer_id = self.customer_box.get().strip().upper()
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
        if not (0 < weight_kg < 50):#if weight is not between 0 and 50kg, show error message
            messagebox.showinfo("Error", "Weight must be between 0 and 50kg")
            return
        
        if not services:    # 空的 list 就是没勾任何服务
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

        self.customer_box.set("")  # 清空顾客选择
        self.weight_entry.delete(0, tk.END)
        for var in self.service_vars.values():
            var.set(False)    # 取消所有勾选
        self.express_var.set(False)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Service Assistant - Orders")
    root.geometry("900x500")

    app = OrderPage(root)
    app.pack(fill="both", expand=True)

    root.mainloop()