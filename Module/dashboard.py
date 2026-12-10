import tkinter as tk
from tkinter import ttk

try:
    from .theme import apply_theme
    from .C_storage import load_orders
    from .G_storage import load_customer_map
    from .Payment_Calculation import load_payments
except ImportError:
    from theme import apply_theme
    from C_storage import load_orders
    from G_storage import load_customer_map
    from Payment_Calculation import load_payments

HIDECOLOUR = "#95A4B8"

class DashboardPage(ttk.Frame):
    def __init__(self, parent,app):
        super().__init__(parent)
        self.app = app  
        apply_theme(self)

        # Load data
        self.total_orders_var = tk.StringVar(value=0)
        self.pending_var = tk.StringVar(value=0)
        self.completed_var = tk.StringVar(value=0)
        self.customer_var = tk.StringVar(value=0)
        self.revenue_var = tk.StringVar(value="RM 0.00")

        self.Page()
        self.refresh_data()

    def Page(self):
        frame = ttk.Frame(self,style="Card.TFrame")
        frame.pack(fill='both',expand=True)
        # 1. Title
        ttk.Label(
            frame,
            text=("Laundry Service Assistant"),
            font=("Times New Roman",20,"bold"),
            ).pack(pady=30,padx=30)
        
        # 2. Welcome Message
        ttk.Label(
            frame,
            text=("Welcome to the Laundry Management System"),
            font=("Segoe UI",15),
            foreground=HIDECOLOUR
        ).pack(pady=15)

        # 3. Statistics Frame
        stats_frame = ttk.Frame(frame)
        stats_frame.pack(fill="x", padx=20, pady=20)
        card = ttk.Frame(stats_frame)
        card.pack(fill='both',side='left',expand=True)
        tcard = ttk.Frame(card)
        tcard.pack(side="left", expand=True, fill="both")
        pcard = ttk.Frame(card)
        pcard.pack(side="left", expand=True, fill="both")
        ccard = ttk.Frame(card)
        ccard.pack(side="left", expand=True, fill="both")
        dcard = ttk.Frame(card)
        dcard.pack(side="left", expand=True, fill="both")
        rcard = ttk.Frame(card)
        rcard.pack(side="left", expand=True, fill="both")

        # 4. Statistics Cards
        ttk.Label(
            tcard,
            text=("Total Orders:"),
            font=("Segoe UI",12,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)
        ttk.Label(
            tcard,
            textvariable =self.total_orders_var,    
            font=("Segoe UI",22,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)

        ttk.Label(
            pcard,
            text=("Pending:"),
            font=("Segoe UI",12,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)
        ttk.Label(
            pcard,
            textvariable =  self.pending_var,
            font=("Segoe UI",22,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)

        ttk.Label(
            ccard,
            text=("Completed:"),
            font=("Segoe UI",12,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)
        ttk.Label(
            ccard,
            textvariable = self.completed_var,
            font=("Segoe UI",22,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)

        ttk.Label(
            dcard,
            text="Total Customers:",
            font=("Segoe UI",12,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)
        ttk.Label(
            dcard,
            textvariable=self.customer_var,
            font=("Segoe UI",22,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)

        ttk.Label(
            rcard,
            text="Total Revenue:",
            font=("Segoe UI",12,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)
        ttk.Label(
            rcard,
            textvariable=self.revenue_var,
            font=("Segoe UI",22,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)

        # 5. Quick Access
        quick_frame = ttk.Frame(frame)
        quick_frame.pack(fill="x", padx=30, pady=10)
        quick_frame.columnconfigure(0, weight=1)
        quick_frame.columnconfigure(1, weight=1)

        ttk.Label(
            quick_frame,
            text=("Quick Access"),
            font=("Segoe UI",22,'bold')
        ).grid(row=0,column=0,columnspan=2,pady=10)

        ttk.Button(
            quick_frame,
            text=("Customer registration"),
            style="Quick.TButton",
            command=lambda: self.app.show_page(self.app.customer)
        ).grid(row=1,column=0,padx=10,pady=10,sticky='ew')

        ttk.Button(
            quick_frame,
            text=("Order Management"),
            style="Quick.TButton",
            command=lambda: self.app.show_page(self.app.order)
        ).grid(row=1,column=1,padx=10,pady=10,sticky='ew')

        ttk.Button(
            quick_frame,
            text=("Service Tracking"),
            style="Quick.TButton",
            command=lambda: self.app.show_page(self.app.tracking)
        ).grid(row=2,column=0,padx=10,pady=10,sticky='ew')

        ttk.Button(
            quick_frame,
            text=("Settings"),
            style="Quick.TButton",
            command=lambda: self.app.show_page(self.app.settings)
        ).grid(row=2,column=1,padx=10,pady=10,sticky='ew')

        ttk.Button(
            quick_frame,
            text=("Summary Report"),
            style="Quick.TButton",
            command=lambda: self.app.show_page(self.app.summary)
        ).grid(row=3,column=0,columnspan=2,padx=10,pady=10,sticky='ew')

    def refresh_data(self):
        # Load data from storage
        customer = load_customer_map()
        self.customer_var.set(str(len(customer)))

        #load orders data   
        orders = load_orders()
        total_orders = len(orders)
        pending = 0 
        completed = 0
        for order in orders:
            if order.get_status() == 'Pending':
                pending += 1
            elif order.get_status() == 'Completed':
                completed += 1
        self.total_orders_var.set(str(total_orders))
        self.pending_var.set(str(pending))
        self.completed_var.set(str(completed))

        payments = load_payments()
        total_revenue = sum(
            float(payment["amount_due"])
            for payment in payments.values()
        )

        self.revenue_var.set(f"RM {total_revenue:.2f}")



if __name__ == '__main__':
    root = tk.Tk()
    root.title("Test")
    root.geometry("600x600")
    root.configure(background="#f1f5f9")

    page = DashboardPage(root)
    page.pack(fill='both',expand=True)

    page.mainloop()