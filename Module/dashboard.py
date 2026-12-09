import tkinter as tk
from tkinter import ttk,messagebox

try:
    from .theme import apply_theme
    from .Customer_Registration import CustomerPage
    from .Order_Management import OrderManagement
    from .GUI_Tracking import TrackingPage
    from .GUI_setting import SettingsPage 
except ImportError:
    from theme import apply_theme
    from Customer_Registration import CustomerPage
    from Order_Management import OrderManagement
    from GUI_Tracking import TrackingPage
    from GUI_setting import SettingsPage
HIDECOLOUR = "#95A4B8"


class DashboardPage(ttk.Frame):
    def __init__(self,parent):
        super().__init__(parent)
        apply_theme(self)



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

        ttk.Label(
            self,
            text=("Pending"),
            font=("Segeo UI",30,"bold"),
        ).pack(anchor='w',pady=15,padx=20)
        
        ttk.Label(
            self,
            text=("Completed"),
            font=("Segeo UI",30,"bold"),
        ).pack(anchor='w',pady=15,padx=20)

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
            command=lambda:OrderManagement()
        ).pack(side='left')

        ttk.Button(
            self,
            text="Service Tracking",
            style="Primary Button",
            command=lambda:TrackingPage()
        ).pack(side='left')


        ttk.Button(
            self,
            text="Settings",
            style="Primary Button",
            command=lambda:SettingsPage()
        ).pack(side='left')

