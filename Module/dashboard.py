import tkinter as tk
from tkinter import ttk,messagebox

try:
    from .theme import apply_theme
    from .Customer_Registration import CustomerPage
    from .C_storage import load_orders
    from .Order_Management import OrderManagement
    from .GUI_Tracking import tracker 
    from .Setting_management import settings 
except ImportError:
    from theme import apply_theme
    from Customer_Registration import CustomerPage
    from C_storage import load_orders
    from GUI_Tracking import tracker
    from Order_Management import OrderManagement
    from Setting_management import settings
HIDECOLOUR = "#95A4B8"


class DashboardPage(ttk.Frame):
    def __init__(self,parent):
        super().__init__(parent)
        apply_theme(self)
        order = load_orders()
        matchstatus = OrderManagement.find_by_status(order)
        for order in orders:
            if matchstatus == 'Pending':
                order += 1
                return order

        
        ttk.Label(
            self,
            text=("Laundry Service Assistant"),
            font=("Times New Roman",25,"bold")
            ).pack(anchor='w',padding=30)

        ttk.Label(
            self,
            text=("Welcome to the Laundry Management Systems"),
            font=("Times New Roman",15),
            foreground=HIDECOLOUR,
            padding=14
        ).pack(anchor='w')

        ttk.Label(
            self,
            text=("Total Order"),
            font=("Segeo UI",30,"bold"),
        ).pack(anchor='w',pady=15,padx=20)

        frame = ttk.Frame(self,padding=30)
        frame.pack(fill="both",expand=True)
        ttk.Label(
            frame,
            text=(len(order)),
            font=("Segeo UI",30,'bold'),
        ).pack(pady=(0,20))

        ttk.Label(
            self,
            text=("Pending"),
            font=("Segeo UI",30,"bold"),
        ).pack(anchor='w',pady=15,padx=20)

        ttk.Label(
            frame,
            text=(load_orders == "Pending"),
            font=("Segeo UI",30,'bold'),
        ).pack(pady=(0,20))
        
        ttk.Label(
            self,
            text=("Completed"),
            font=("Segeo UI",30,"bold"),
        ).pack(anchor='w',pady=15,padx=20)

        ttk.Label(
            frame,
            text=(Pending),
            font=("Segeo UI",30,'bold'),
        ).pack(pady=(0,20))


        ttk.Label(
            self,
            text=("Function"),
            font=("Segeo UI",20,"bold"),
        ).pack(side='left',pady=15,padx=20)

        ttk.Button(
            self,
            text="Customer Registration",
            style="Primary Button",
            command=lambda:CustomerPage()
        ).pack(side='left')

        ttk.Button(
            self,
            text="Order Management",
            style="Primary Button",
            command=lambda:load_orders()
        ).pack(side='left')

        ttk.Button(
            self,
            text="Service Tracking",
            style="Primary Button",
            command=lambda:tracker()
        ).pack(side='left')


        ttk.Button(
            self,
            text="Settings",
            style="Primary Button",
            command=lambda:settings()
        ).pack(side='left')

