import tkinter as tk
from tkinter import ttk

try:
    from .theme import apply_theme
except ImportError:
    from theme import apply_theme

HIDECOLOUR = "#95A4B8"

class DashboardPage(ttk.Frame):
    def __init__(self, parent,app):
        super().__init__(parent)
        apply_theme(self)
        self.app = app  
        self.orders = {"pending": 12, "completed": 22}
        self.completed = self.orders["completed"]
        self.pending = self.orders["pending"]
        self.order = self.pending + self.completed

        self.Page()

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

        # 4. Three Statistics Cards
        ttk.Label(
            tcard,
            text=("Total Orders:"),
            font=("Segoe UI",12,'bold'),
            style="Card.TLabel"
        ).pack(pady=5)
        ttk.Label(
            tcard,
            text=(f"{self.order}"),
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
            text=(f"{self.pending}"),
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
            text=(f"{self.completed}"),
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
            command=lambda: self.show_page(self.app.customer)
        ).grid(row=1,column=0,padx=10,pady=10,sticky='ew')

        ttk.Button(
            quick_frame,
            text=("Order Management"),
            style="Quick.TButton",
            command=lambda: self.show_page(self.app.order)
        ).grid(row=1,column=1,padx=10,pady=10,sticky='ew')

        ttk.Button(
            quick_frame,
            text=("Service Tracking"),
            style="Quick.TButton",
            command=lambda: self.show_page(self.app.tracking)
        ).grid(row=2,column=0,padx=10,pady=10,sticky='ew')

        ttk.Button(
            quick_frame,
            text=("Settings"),
            style="Quick.TButton",
            command=lambda: self.show_page(self.app.settings)
        ).grid(row=2,column=1,padx=10,pady=10,sticky='ew')

    def show_page(self,page):
        self.notebook.select(page)

if __name__ == '__main__':
    root = tk.Tk()
    root.title("Test")
    root.geometry("600x600")
    root.configure(background="#f1f5f9")
    page = DashboardPage(root)
    page.pack(fill='both',expand=True)

    page.mainloop()