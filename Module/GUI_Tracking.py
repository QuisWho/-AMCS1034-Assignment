# Gemini!
import ctypes
import math
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

try:
    from .theme import apply_theme
    from .Order_Management import OrderManagement, STATUS_FLOW
    from . import C_storage
    from . import G_storage
    from .Payment_Calculation import PAYMENT_METHODS, process_payment, load_payments
    from .Setting_management import load_settings
except ImportError:
    from theme import apply_theme
    from Order_Management import OrderManagement, STATUS_FLOW
    from C_storage import save_orders,load_orders
    import G_storage
    from Payment_Calculation import PAYMENT_METHODS, process_payment, load_payments
    from Setting_management import load_settings

#import这么多? 根本就没有这种代码D:
try:
    from . import Service_Tracking as tracker 
except ImportError:
    try:
        import Service_Tracking as tracker
    except ImportError:
        import Service_Tracking as tracker
# 不管了 这代码能动就别乱碰


class TrackingPage(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent, padding=15)
        apply_theme(self)

        self.manager = OrderManagement()
        self.customer_map = {}

        # --- 页面标题 ---
        title = ttk.Label(
            self,
            text="Order Tracking & Billing",
            font=("Segoe UI", 18, "bold"),
        )
        title.pack(anchor="w", pady=(0, 12))

        # --- 顶部控制栏：筛选状态 + 单号查询 + 刷新 ---
        top_bar = ttk.Frame(self)
        top_bar.pack(fill="x", pady=(0, 10))

        ttk.Label(top_bar, text="Filter:").pack(side="left", padx=(0, 5))
        self.filter_var = tk.StringVar(value="All")
        filter_options = ["All", "Active (In Progress)"] + list(STATUS_FLOW)
        self.filter_combo = ttk.Combobox(
            top_bar,
            textvariable=self.filter_var,
            values=filter_options,
            state="readonly",
            width=18,
        )
        self.filter_combo.pack(side="left", padx=(0, 20))
        self.filter_combo.bind("<<ComboboxSelected>>", lambda e: self.populate_table())

        ttk.Label(top_bar, text="Search Order ID:").pack(side="left", padx=(0, 5))
        self.search_entry = ttk.Entry(top_bar, width=16)
        self.search_entry.pack(side="left", padx=(0, 6))
        self.search_entry.bind("<Return>", lambda e: self.search_order())

        ttk.Button(top_bar, text="Search", command=self.search_order).pack(
            side="left", padx=(0, 10)
        )
        ttk.Button(top_bar, text="Refresh", command=self.refresh_data).pack(
            side="right"
        )

        # --- 中间订单表格 ---
        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True)

        columns = (
            "order_id",
            "customer",
            "order_type",
            "weight",
            "services",
            "status",
            "total",
            "date",
        )
        self.tree = ttk.Treeview(
            table_frame, columns=columns, show="headings", selectmode="browse"
        )

        headings = {
            "order_id": ("Order ID", 80, "center"),
            "customer": ("Customer", 140, "w"),
            "order_type": ("Type", 80, "center"),
            "weight": ("Weight (kg)", 85, "center"),
            "services": ("Services", 170, "w"),
            "status": ("Status", 95, "center"),
            "total": ("Total (RM)", 90, "e"),
            "date": ("Date", 95, "center"),
        }

        for col, (text, width, anchor) in headings.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor=anchor)

        scrollbar = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.tree.yview
        )
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # 区分待处理与已完成的视觉颜色
        self.tree.tag_configure("completed", foreground="#2e7d32", background="#f1f8e9")
        self.tree.tag_configure("express", foreground="#b71c1c")

        # 双击订单行直接看费用明细
        self.tree.bind("<Double-1>", lambda e: self.show_bill())

        # --- 底部操作按钮 + 数量统计 ---
        bottom_bar = ttk.Frame(self)
        bottom_bar.pack(fill="x", pady=(12, 0))

        ttk.Button(
            bottom_bar,
            text="Advance Status (Next Step)",
            command=self.advance_selected_status,
        ).pack(side="left", padx=(0, 10))

        ttk.Button(
            bottom_bar,
            text="View Bill / Receipt",
            command=self.show_bill,
        ).pack(side="left")

        self.summary_label = ttk.Label(bottom_bar, text="")
        self.summary_label.pack(side="right")

        self.refresh_data()

    def refresh_data(self):
        """刷新订单数据和表格显示"""
        # 原本的刷新逻辑
        self.customer_map = G_storage.load_customer_map()
        self.manager.clear()

        for order in C_storage.load_orders():
            self.manager.add_order(order)

        self.populate_table()

    def _format_customer(self, customer_id):
        info = self.customer_map.get(customer_id)
        if info and info.get("name"):
            return f"{customer_id} - {info['name']}"
        return customer_id

    def populate_table(self):#这个函数就是刷新表格的内容
        """根据当前筛选条件刷新表格内容"""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for row_id in self.tree.get_children():
            self.tree.delete(row_id)

        all_orders = self.manager.get_all()
        selected_filter = self.filter_var.get()

        if selected_filter == "All":
            visible_orders = all_orders
        elif selected_filter == "Active (In Progress)":
            visible_orders = [
                o for o in all_orders if o.get_status() != STATUS_FLOW[-1]
            ]
        else:
            visible_orders = tracker.filter_by_status(all_orders, selected_filter)

        for order in visible_orders:
            tags = []
            if order.get_status() == STATUS_FLOW[-1]:
                tags.append("completed")
            elif order.get_order_type() == "Express":
                tags.append("express")

            self.tree.insert(
                "",
                tk.END,
                iid=order.get_order_id(),
                values=(
                    order.get_order_id(),
                    self._format_customer(order.get_customer_id()),
                    order.get_order_type(),
                    f"{order.get_weight_kg():.1f}",
                    ", ".join(order.get_services()),
                    order.get_status(),
                    f"{order.get_total():.2f}",
                    order.get_date(),
                ),
                tags=tuple(tags),
            )

        # 更新底部待处理与已完成统计
        total_count = len(all_orders)
        completed_count = len(tracker.filter_by_status(all_orders, STATUS_FLOW[-1]))
        active_count = total_count - completed_count
        self.summary_label.config(
            text=f"Total: {total_count}  |  In Progress: {active_count}  |  Completed: {completed_count}"
        )

    def _get_selected_order(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an order from the list first.")
            return None
        return self.manager.find_by_id(selected[0])

    def advance_selected_status(self):
        order = self._get_selected_order()
        if order is None:
            return

        current_status = order.get_status()
        next_status = tracker.get_next_status(current_status)

        if next_status is None:
            messagebox.showinfo(
                "Already Completed",
                f"Order {order.get_order_id()} is already '{current_status}'.",
            )
            return

        if tracker.advance_order_status(order):
            try:
                C_storage.save_orders(self.manager.get_all())
            except OSError as error:
                messagebox.showerror("File Error", f"Could not save changes:\n{error}")
                return

            self.populate_table()
            if self.tree.exists(order.get_order_id()):
                self.tree.selection_set(order.get_order_id())

            messagebox.showinfo(
                "Status Updated",
                f"Order {order.get_order_id()} moved from '{current_status}' to '{next_status}'.",
            )

    def search_order(self):
        order_id = self.search_entry.get().strip().upper()
        if not order_id:
            messagebox.showerror("Error", "Please enter an Order ID (e.g. O001).")
            return

        order = self.manager.find_by_id(order_id)
        if order is None:
            messagebox.showwarning("Not Found", f"Order '{order_id}' not found.")
            return

        next_step = tracker.get_next_status(order.get_status()) or "Done (No further step)"
        total = order.get_total()

        messagebox.showinfo(
            "Order Status Info",
            f"Order ID: {order.get_order_id()}\n"
            f"Customer: {self._format_customer(order.get_customer_id())}\n"
            f"Order Type: {order.get_order_type()}\n"
            f"Current Status: {order.get_status()}\n"
            f"Next Step: {next_step}\n"
            f"Services: {', '.join(order.get_services())}\n"
            f"Weight: {order.get_weight_kg():.1f} kg\n"
            f"Total Payable: RM {total:.2f}",
        )

    def download_receipt(self, order, payment_record, dialog_parent):
        """Save a text receipt for a successfully paid order."""
        order_id = order.get_order_id()
        customer = self.customer_map.get(order.get_customer_id(), {})
        customer_name = customer.get("name", "N/A")#这是获取客户姓名，如果没有就显示"N/A"

        lines = [#小票内容
            "=" * 40,
            "          LAUNDRY SERVICE",
            "               RECEIPT",
            "=" * 40,
            f"Receipt ID:      RCP-{order_id}",
            f"Order ID:        {order_id}",
            f"Payment Date:    {payment_record['paid_at']}",
            f"Order Date:      {order.get_date()}",
            "",
            f"Customer ID:     {order.get_customer_id()}",
            f"Customer Name:   {customer_name}",
            f"Order Type:      {order.get_order_type()}",
            f"Weight:          {order.get_weight_kg():.1f} kg",
            "",
            "Services:",
        ]

        for label, amount in order.get_cost_breakdown():#嗯， 还是小票内容
            lines.append(f"  {label}: RM {amount:.2f}")

        lines.extend([#是的 这就是小票内容
            "-" * 40,
            f"Amount Due:      RM {payment_record['amount_due']}",
            f"Amount Paid:     RM {payment_record['amount_paid']}",
            f"Change:          RM {payment_record['change']}",
            f"Payment Method:  {payment_record['method']}",
            "Payment Status:  PAID",
            "=" * 40,
            "             Thank You!",
            "=" * 40,
        ])

        file_path = filedialog.asksaveasfilename(#弹出保存文件对话框
            parent=dialog_parent,
            title="Save Receipt",
            initialfile=f"Receipt_{order_id}.txt",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")],
        )

        if not file_path:# 用户取消保存
            return

        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write("\n".join(lines))#这是将小票内容写入文件
        except OSError as error:
            messagebox.showerror(
                "Save Error",
                f"Could not save receipt:\n{error}",
                parent=dialog_parent,#这是将错误信息显示在弹窗上
            )
            return

        messagebox.showinfo(
            "Receipt Saved",
            f"Receipt saved successfully:\n{file_path}",
            parent=dialog_parent,
        )

    def _build_payment_section(self, parent, order, dialog_parent):
        """在小票弹窗底部挂载收款区（自动区分未付款 / 已付款）"""
        order_id = order.get_order_id()
        amount_due = order.get_total()
        section = ttk.LabelFrame(parent, text="Payment", padding=10)
        section.pack(fill="x", pady=(14, 0))

        def render():#是的，这个函数就是先清空，再根据订单状态显示不同的内容
            for w in section.winfo_children():
                w.destroy()

            # 拦住 nan / inf 压测单，防止收款计算异常
            if not math.isfinite(amount_due):
                ttk.Label(
                    section,
                    text="Invalid order total (cannot process payment).",
                    foreground="#b71c1c",
                ).pack(anchor="w")
                return

            record = load_payments().get(order_id)#很长，但其实就是去找这个订单的付款记录
            if record:
                ttk.Label(
                    section,
                    text=f"PAID  ({record['method']})  •  {record['paid_at']}",
                    foreground="#2e7d32",
                    font=("Segoe UI", 10, "bold"),
                ).pack(anchor="w")
                ttk.Label(
                    section,
                    text=f"Paid: RM {record['amount_paid']}   |   Change: RM {record['change']}",
                ).pack(anchor="w", pady=(4, 0))
                ttk.Button(
                    section,
                    text="Download Receipt",
                    command=lambda: self.download_receipt(order, record, dialog_parent),
                ).pack(anchor="e", pady=(8, 0))
                return

            method_var = tk.StringVar(value=PAYMENT_METHODS[0])
            #tk.StringVar 是 Tkinter 中的一个变量类，用于在 GUI 中存储和跟踪字符串值。它允许你创建一个可变的字符串变量，并且可以与 Tkinter 小部件（如 Entry、Label、Combobox 等）绑定，从而实现数据的动态更新和交互
            paid_var = tk.StringVar(value=f"{amount_due:.2f}")

            row1 = ttk.Frame(section)
            row1.pack(fill="x", pady=(0, 6))
            ttk.Label(row1, text="Method:", width=12).pack(side="left")
            method_cb = ttk.Combobox(
                row1,
                textvariable=method_var,
                values=PAYMENT_METHODS,
                state="readonly",
                width=18,
            )
            method_cb.pack(side="left", fill="x", expand=True)

            row2 = ttk.Frame(section)
            row2.pack(fill="x", pady=(0, 8))
            ttk.Label(row2, text="Amount (RM):", width=12).pack(side="left")
            paid_entry = ttk.Entry(row2, textvariable=paid_var)
            paid_entry.pack(side="left", fill="x", expand=True)

            def on_method_change(_event=None):
                if method_var.get() == "Cash":
                    paid_entry.config(state="normal")
                    paid_entry.focus_set()
                    paid_entry.select_range(0, "end")
                else:
                    paid_var.set(f"{amount_due:.2f}")
                    paid_entry.config(state="disabled")

            method_cb.bind("<<ComboboxSelected>>", on_method_change)

            def on_confirm():
                method = method_var.get()
                try:
                    paid = float(paid_var.get().strip())
                    if not math.isfinite(paid):
                        raise ValueError("Please enter a valid number.")
                    res = process_payment(order_id, amount_due, paid, method)
                except ValueError as e:
                    messagebox.showerror("Payment Error", str(e), parent=dialog_parent)
                    return
                except OSError as e:
                    messagebox.showerror("File Error", f"Could not save payment:\n{e}", parent=dialog_parent)
                    return

                messagebox.showinfo(
                    "Payment Confirmed",
                    f"Order {order_id} paid via {res['method']}.\n"
                    f"Paid: RM {res['amount_paid']}\n"
                    f"Change: RM {res['change']}",
                    parent=dialog_parent,
                )
                render()

            ttk.Button(section, text="Confirm Payment", command=on_confirm).pack(anchor="e")

        render()

    def show_bill(self):
        """弹窗展示各项服务费用明细、应付总额与收款操作"""
        order = self._get_selected_order()
        if order is None:
            return

        total_due = order.get_total()

        bill_win = tk.Toplevel(self)
        bill_win.title(f"Bill - {order.get_order_id()}")
        bill_win.minsize(420, 0)
        bill_win.resizable(False, False)

        container = ttk.Frame(bill_win, padding=20)
        container.pack(fill="both", expand=True)

        ttk.Label(
            container,
            text="LAUNDRY SERVICE BILL",
            font=("Segoe UI", 14, "bold"),
        ).pack(pady=(0, 10))

        # 基本信息
        info_text = (
            f"Order ID:   {order.get_order_id()} ({order.get_order_type()})\n"
            f"Customer:   {self._format_customer(order.get_customer_id())}\n"
            f"Date:       {order.get_date()}\n"
            f"Status:     {order.get_status()}\n"
            f"Weight:     {order.get_weight_kg():.1f} kg"
        )
        ttk.Label(container, text=info_text, font=("Consolas", 10), justify="left").pack(
            anchor="w", pady=(0, 10)
        )

        ttk.Separator(container, orient="horizontal").pack(fill="x", pady=6)

        # 各项服务费用明细
        ttk.Label(container, text="Itemized Charges:", font=("Segoe UI", 10, "bold")).pack(
            anchor="w", pady=(2, 4)
        )

        items_frame = ttk.Frame(container)
        items_frame.pack(fill="x")

        for label, amount in order.get_cost_breakdown():
            row = ttk.Frame(items_frame)
            row.pack(fill="x", pady=2)
            ttk.Label(row, text=label).pack(side="left")
            ttk.Label(row, text=f"RM {amount:.2f}").pack(side="right")

        ttk.Separator(container, orient="horizontal").pack(fill="x", pady=10)

        # 应付总额
        total_row = ttk.Frame(container)
        total_row.pack(fill="x")
        ttk.Label(
            total_row, text="Total Amount Due:", font=("Segoe UI", 12, "bold")
        ).pack(side="left")
        ttk.Label(
            total_row,
            text=f"RM {total_due:.2f}",
            font=("Segoe UI", 12, "bold"),
        ).pack(side="right")

        # 底部收款区块
        self._build_payment_section(container, order, bill_win)

        ttk.Button(container, text="Close", command=bill_win.destroy).pack(pady=(14, 0))


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Tracking & Billing (Standalone Test)")
    root.geometry("920x520")

    style = ttk.Style()
    style.theme_use("clam")

    page = TrackingPage(root)
    page.pack(fill="both", expand=True)

    root.mainloop()