#GPT!
import tkinter as tk
from tkinter import ttk, messagebox
import csv
from pathlib import Path

try:
    from .theme import apply_theme
except ImportError:
    from theme import apply_theme

# Store customers.csv in the project root folder
DATA_FILE = Path(__file__).resolve().parent.parent / "customers.csv"


class CustomerPage(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        self.customers = []
        self.selected_customer_id = None
        self.next_customer_id = 1

        apply_theme(self.winfo_toplevel())
        self.configure(style="Page.TFrame")
        self.setup_style()
        self.create_header()
        self.create_content()

        self.load_customers()

    def clear_search_placeholder(self, event):
        if self.search_entry.get() == self.search_placeholder:
            self.search_entry.delete(0, tk.END)
            self.search_entry.configure(foreground="black")


    def restore_search_placeholder(self, event):
        if not self.search_entry.get():
            self.search_entry.insert(0, self.search_placeholder)
            self.search_entry.configure(foreground="gray")

    # -------------------- STYLE --------------------

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Page.TFrame",
            background="#F1F5F9"
        )

        style.configure(
            "Card.TFrame",
            background="#FFFFFF"
        )

        style.configure(
            "Title.TLabel",
            background="#F1F5F9",
            foreground="#172D4D",
            font=("Segoe UI", 22, "bold")
        )

        style.configure(
            "Subtitle.TLabel",
            background="#F1F5F9",
            foreground="#64748B",
            font=("Segoe UI", 10)
        )

        style.configure(
            "CardTitle.TLabel",
            background="#FFFFFF",
            foreground="#172D4D",
            font=("Segoe UI", 13, "bold")
        )

        style.configure(
            "Field.TLabel",
            background="#FFFFFF",
            foreground="#475569",
            font=("Segoe UI", 10)
        )

        style.configure(
            "TEntry",
            font=("Segoe UI", 10),
            padding=7
        )

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=8,
            background="#2563EB",
            foreground="#FFFFFF"
        )

        style.map(
            "Primary.TButton",
            background=[("active", "#1D4ED8")]
        )

        style.configure(
            "TButton",
            font=("Segoe UI", 10),
            padding=7
        )

        style.configure(
            "Treeview",
            font=("Segoe UI", 10),
            rowheight=32,
            background="#FFFFFF",
            fieldbackground="#FFFFFF"
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#E2E8F0",
            foreground="#334155",
            padding=8
        )

        style.map(
            "Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", "#172D4D")]
        )

    # -------------------- HEADER --------------------

    def create_header(self):
        header = tk.Frame(self, bg="#172D4D", height=95)
        header.pack(fill="x")
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="LaundryCare",
            font=("Segoe UI", 19, "bold"),
            bg="#172D4D",
            fg="#FFFFFF"
        )
        title.pack(anchor="w", padx=30, pady=(15, 0))

        subtitle = tk.Label(
            header,
            text="CUSTOMER MANAGEMENT",
            font=("Segoe UI", 9),
            bg="#172D4D",
            fg="#A9C7E8"
        )
        subtitle.pack(anchor="w", padx=32)

        page_title = ttk.Label(
            self,
            text="Customer Management",
            style="Title.TLabel"
        )
        page_title.pack(anchor="w", padx=30, pady=(22, 2))

        description = ttk.Label(
            self,
            text="Register and manage your customer records.",
            style="Subtitle.TLabel"
        )
        description.pack(anchor="w", padx=30)

    # -------------------- MAIN CONTENT --------------------

    def create_content(self):
        content = ttk.Frame(self, style="Page.TFrame")
        content.pack(fill="both", expand=True, padx=30, pady=20)

        # Left: Registration form
        form_card = ttk.Frame(
            content,
            style="Card.TFrame",
            padding=20
        )
        form_card.pack(side="left", fill="y", padx=(0, 15))

        ttk.Label(
            form_card,
            text="Customer Details",
            style="CardTitle.TLabel"
        ).pack(anchor="w", pady=(0, 18))

        ttk.Label(
            form_card,
            text="Customer ID",
            style="Field.TLabel"
        ).pack(anchor="w")

        self.id_label = tk.Label(
            form_card,
            text="Generated automatically",
            bg="#F1F5F9",
            fg="#64748B",
            font=("Segoe UI", 10),
            anchor="w",
            padx=10,
            pady=8
        )
        self.id_label.pack(fill="x", pady=(5, 15))

        ttk.Label(
            form_card,
            text="Customer Name",
            style="Field.TLabel"
        ).pack(anchor="w")

        self.name_entry = ttk.Entry(form_card, width=28)
        self.name_entry.pack(fill="x", pady=(5, 15))

        ttk.Label(
            form_card,
            text="Contact Number",
            style="Field.TLabel"
        ).pack(anchor="w")

        self.contact_entry = ttk.Entry(form_card, width=28)
        self.contact_entry.pack(fill="x", pady=(5, 20))

        ttk.Button(
            form_card,
            text="＋  Add Customer",
            style="Primary.TButton",
            command=self.register
        ).pack(fill="x", pady=4)

        ttk.Button(
            form_card,
            text="Update Selected",
            command=self.update_customer
        ).pack(fill="x", pady=4)

        ttk.Button(
            form_card,
            text="Delete Selected",
            style="Delete.TButton",
            command=self.delete_customer
        ).pack(fill="x", pady=4)

        ttk.Button(
            form_card,
            text="Clear Form",
            command=self.clear_form
        ).pack(fill="x", pady=4)

        # Right: Customer records
        records_card = ttk.Frame(
            content,
            style="Card.TFrame",
            padding=20
        )
        records_card.pack(side="left", fill="both", expand=True)

        top_row = ttk.Frame(
            records_card,
            style="Card.TFrame"
        )
        top_row.pack(fill="x", pady=(0, 15))

        ttk.Label(
            top_row,
            text="Customer Records",
            style="CardTitle.TLabel"
        ).pack(side="left")

        self.count_label = ttk.Label(
            top_row,
            text="0 customers",
            style="Field.TLabel"
        )
        self.count_label.pack(side="right")

        # Search bar
        search_row = ttk.Frame(
            records_card,
            style="Card.TFrame"
        )
        search_row.pack(fill="x", pady=(0, 12))

        self.search_entry = ttk.Entry(search_row)
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 8)
        )

        self.search_placeholder = "Search by ID, name or contact"

        self.search_entry.insert(0, self.search_placeholder)
        self.search_entry.configure(foreground="gray")

        self.search_entry.bind(
            "<FocusIn>",
            self.clear_search_placeholder
        )

        self.search_entry.bind(
            "<FocusOut>",
            self.restore_search_placeholder
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_customer()
        )

        ttk.Button(
            search_row,
            text="Search",
            command=self.search_customer
        ).pack(side="left")

        ttk.Button(
            search_row,
            text="Show All",
            command=self.refresh_table
        ).pack(side="left", padx=(5, 0))

        # Table
        table_frame = ttk.Frame(records_card)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "name", "contact")

        self.customer_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        self.customer_table.heading("id", text="Customer ID")
        self.customer_table.heading("name", text="Customer Name")
        self.customer_table.heading("contact", text="Contact Number")

        self.customer_table.column("id", width=100)
        self.customer_table.column("name", width=160)
        self.customer_table.column("contact", width=140)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.customer_table.yview
        )

        self.customer_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.customer_table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.customer_table.bind(
            "<<TreeviewSelect>>",
            self.select_customer
        )

    # -------------------- DATA PROCESSING --------------------

    def load_customers(self):
        try:
            with open(
                DATA_FILE,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:
                reader = csv.DictReader(file)
                self.customers = list(reader)

        except FileNotFoundError:
            self.customers = []

        except (OSError, csv.Error) as error:
            messagebox.showerror("File Error", str(error))
            self.customers = []

        self.next_customer_id = 1

        for customer in self.customers:
            try:
                number = int(customer["id"][1:])
                self.next_customer_id = max(
                    self.next_customer_id,
                    number + 1
                )
            except (ValueError, KeyError, TypeError):
                continue

        self.refresh_table()

    def save_customers(self):
        with open(
            DATA_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["id", "name", "contact"]
            )
            writer.writeheader()
            writer.writerows(self.customers)

    def refresh_table(self, records=None):
        if records is None:
            records = self.customers

        for item in self.customer_table.get_children():
            self.customer_table.delete(item)

        for customer in records:
            self.customer_table.insert(
                "",
                tk.END,
                values=(
                    customer["id"],
                    customer["name"],
                    customer["contact"]
                )
            )

        self.count_label.config(
            text=f"{len(records)} customers"
        )

    # -------------------- CUSTOMER ACTIONS --------------------

    def register(self):
        name = self.name_entry.get().strip()
        contact = self.contact_entry.get().strip()

        if not name or not contact:
            messagebox.showerror(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        if not name.replace(" ", "").isalpha():
            messagebox.showerror(
                "Invalid Name",
                "Please enter a valid customer name."
            )
            return

        if not contact.isdigit():
            messagebox.showerror(
                "Invalid Contact",
                "Contact number must contain digits only."
            )
            return

        customer_id = f"C{self.next_customer_id:03d}"

        customer = {
            "id": customer_id,
            "name": name,
            "contact": contact
        }

        self.customers.append(customer)

        try:
            self.save_customers()
        except OSError as error:
            self.customers.pop()
            messagebox.showerror("File Error", str(error))
            return

        self.next_customer_id += 1
        self.refresh_table()
        self.clear_form()

        messagebox.showinfo(
            "Success",
            f"Customer {customer_id} registered successfully!"
        )

    def select_customer(self, event=None):
        selected = self.customer_table.selection()

        if not selected:
            return

        values = self.customer_table.item(
            selected[0],
            "values"
        )

        self.selected_customer_id = values[0]

        self.id_label.config(text=values[0])
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, values[1])

        self.contact_entry.delete(0, tk.END)
        self.contact_entry.insert(0, values[2])

    def update_customer(self):
        if self.selected_customer_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a customer first."
            )
            return

        name = self.name_entry.get().strip()
        contact = self.contact_entry.get().strip()

        if not name or not contact:
            messagebox.showerror(
                "Missing Information",
                "Please fill in all fields."
            )
            return

        if not name.replace(" ", "").isalpha():
            messagebox.showerror(
                "Invalid Name",
                "Please enter a valid customer name."
            )
            return

        if not contact.isdigit():
            messagebox.showerror(
                "Invalid Contact",
                "Contact number must contain digits only."
            )
            return

        for customer in self.customers:
            if customer["id"] == self.selected_customer_id:
                old_name = customer["name"]
                old_contact = customer["contact"]

                customer["name"] = name
                customer["contact"] = contact

                try:
                    self.save_customers()
                except OSError as error:
                    customer["name"] = old_name
                    customer["contact"] = old_contact
                    messagebox.showerror("File Error", str(error))
                    return

                self.refresh_table()
                self.clear_form()

                messagebox.showinfo(
                    "Success",
                    "Customer information updated."
                )
                return

    def delete_customer(self):
        if self.selected_customer_id is None:
            messagebox.showwarning(
                "No Selection",
                "Please select a customer first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete customer {self.selected_customer_id}?"
        )

        if not confirm:
            return

        original = self.customers[:]

        self.customers = [
            customer
            for customer in self.customers
            if customer["id"] != self.selected_customer_id
        ]

        try:
            self.save_customers()
        except OSError as error:
            self.customers = original
            messagebox.showerror("File Error", str(error))
            return

        self.refresh_table()
        self.clear_form()

        messagebox.showinfo(
            "Success",
            "Customer deleted successfully."
        )

    def search_customer(self):
        keyword = self.search_entry.get().strip().lower()

        if keyword == self.search_placeholder.lower():
            keyword = ""

        if not keyword:
            self.refresh_table()
            return

        results = []

        for customer in self.customers:
            if (
                keyword in customer["id"].lower()
                or keyword in customer["name"].lower()
                or keyword in customer["contact"].lower()
            ):
                results.append(customer)

        self.refresh_table(results)

        if not results:
            messagebox.showinfo(
                "Search",
                "No matching customer found."
            )

    def clear_form(self):
        self.selected_customer_id = None

        self.id_label.config(
            text="Generated automatically"
        )

        self.name_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)

        for item in self.customer_table.selection():
            self.customer_table.selection_remove(item)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("LaundryCare - Customer Management")
    root.geometry("1100x700")
    root.minsize(900, 600)
    root.configure(bg="#F1F5F9")

    page = CustomerPage(root)
    page.pack(fill="both", expand=True)
    root.mainloop()
        
