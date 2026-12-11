# Gemini!
import ctypes
import math
import tkinter as tk
from tkinter import ttk

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

try:
    from .theme import apply_theme
    from .Order_Management import STATUS_FLOW
    from . import G_storage
    from .Payment_Calculation import load_payments
    from .Setting_management import load_settings
except ImportError:
    from theme import apply_theme
    from Order_Management import STATUS_FLOW
    import G_storage
    from Payment_Calculation import load_payments
    from Setting_management import load_settings


class SummaryPage(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=15)
        apply_theme(self)

        # --- 顶部标题 + 刷新按钮 ---
        header = ttk.Frame(self)
        header.pack(fill="x", pady=(0, 14))
        ttk.Label(
            header, text="Summary & Report", font=("Segoe UI", 18, "bold")
        ).pack(side="left")
        ttk.Button(header, text="Refresh", command=self.refresh_data).pack(side="right")

        # --- 第一排：4 张核心数据卡片 ---
        cards_frame = ttk.Frame(self)
        cards_frame.pack(fill="x", pady=(0, 14))

        self.card_vars = {}
        cards = [
            ("customers", "Total Customers"),
            ("orders", "Total Orders"),
            ("billed", "Total Billed (RM)"),
            ("collected", "Payment Summary"),
        ]
        for i, (key, label) in enumerate(cards):
            cards_frame.columnconfigure(i, weight=1)
            box = ttk.LabelFrame(cards_frame, text=label, padding=12)
            box.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 8, 0))

            var = tk.StringVar(value="-")
            self.card_vars[key] = var
            if key == "collected":
                unpaid_var = tk.StringVar(value="-")
                self.unpaid_var = unpaid_var
                for row, (label, value_var, color) in enumerate((
                    ("Collected", var, "#15803D"),
                    ("Unpaid", unpaid_var, "#DC2626"),
                )):
                    ttk.Label(
                        box,
                        text=label,
                        foreground=color,
                        font=("Segoe UI", 10, "bold")
                    ).grid(row=row, column=0, sticky="w", pady=2)
                    ttk.Label(
                        box,
                        textvariable=value_var,
                        foreground=color,
                        font=("Segoe UI", 11, "bold")
                    ).grid(row=row, column=1, sticky="e", padx=(8, 0), pady=2)
                box.columnconfigure(1, weight=1)
            else:
                ttk.Label(box, textvariable=var, font=("Segoe UI", 13, "bold")).pack(anchor="w")

        # --- 第二排：左右两个明细表格（订单状态 & 服务热度） ---
        tables_frame = ttk.Frame(self)
        tables_frame.pack(fill="both", expand=True)
        tables_frame.columnconfigure(0, weight=1)
        tables_frame.columnconfigure(1, weight=1)
        tables_frame.rowconfigure(0, weight=1)

        # 左表：各状态 & 订单类型分布
        left_box = ttk.LabelFrame(tables_frame, text="Order Breakdown", padding=10)
        left_box.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        self.status_tree = ttk.Treeview(
            left_box, columns=("item", "count"), show="headings", height=8
        )
        self.status_tree.heading("item", text="Category")
        self.status_tree.heading("count", text="Orders")
        self.status_tree.column("item", anchor="w", width=180)
        self.status_tree.column("count", anchor="center", width=80)
        self.status_tree.pack(fill="both", expand=True)

        # 右表：各项洗衣服务被点次数
        right_box = ttk.LabelFrame(tables_frame, text="Service Popularity", padding=10)
        right_box.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        self.service_tree = ttk.Treeview(
            right_box, columns=("service", "count"), show="headings", height=8
        )
        self.service_tree.heading("service", text="Service")
        self.service_tree.heading("count", text="Times Selected")
        self.service_tree.column("service", anchor="w", width=180)
        self.service_tree.column("count", anchor="center", width=100)
        self.service_tree.pack(fill="both", expand=True)

        self.refresh_data()

    def refresh_data(self):
        """重新读取 CSV,统一重算所有统计卡片和两张明细表"""
        customers = G_storage.load_customer_map()
        orders = G_storage.load_order_objects()
        payments = load_payments()

        # 1. 初始化计数器
        status_counts = {s: 0 for s in STATUS_FLOW}
        type_counts = {"Standard": 0, "Express": 0}
        service_counts = {s: 0 for s in load_settings()}
        total_billed = 0.0
        total_collected = 0.0

        # 2. 遍历一次订单，把所有数据算齐
        for order in orders:
            status = order.get_status()
            status_counts[status] = status_counts.get(status, 0) + 1

            otype = order.get_order_type()
            type_counts[otype] = type_counts.get(otype, 0) + 1

            for svc in order.get_services():
                service_counts[svc] = service_counts.get(svc, 0) + 1

            total = order.get_total()
            if math.isfinite(total):
                total_billed += total
                if order.get_order_id() in payments:
                    total_collected += total

        unpaid = total_billed - total_collected

        # 3. 更新顶部 4 张卡片
        self.card_vars["customers"].set(str(len(customers)))
        self.card_vars["orders"].set(str(len(orders)))
        self.card_vars["billed"].set(f"RM {total_billed:.2f}")
        self.card_vars["collected"].set(f"RM {total_collected:.2f}")
        self.unpaid_var.set(f"RM {unpaid:.2f}")

        # 4. 更新左右两张表
        for tree in (self.status_tree, self.service_tree):
            for row_id in tree.get_children():
                tree.delete(row_id)

        for status, count in status_counts.items():
            self.status_tree.insert("", tk.END, values=(f"Status: {status}", count))
        for otype, count in type_counts.items():
            self.status_tree.insert("", tk.END, values=(f"Type: {otype}", count))

        for svc, count in service_counts.items():
            self.service_tree.insert("", tk.END, values=(svc, count))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Summary Report (Standalone Test)")
    root.geometry("820x460")

    style = ttk.Style()
    style.theme_use("clam")

    page = SummaryPage(root)
    page.pack(fill="both", expand=True)

    root.mainloop()