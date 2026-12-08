#ChatGPT teaching
import tkinter as tk
from tkinter import ttk,messagebox
import csv


class CustomerPage(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent)
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TLabel",
            font=("Segoe UI", 11)
        )

        style.configure(
            "TButton",
            font=("Segoe UI", 11),
            padding=6
        )

        style.configure(
            "TEntry",
            font=("Segoe UI", 11),
            padding=5
        )

        self.customers = []
        self.next_customer_id = 1

        # Page title
        title = ttk.Label(
            self,
            text="Customer Registration",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=20)

        # Customer Name
        name_label = ttk.Label(self, text="Customer Name:")
        name_label.pack()

        self.name_entry = ttk.Entry(self, width=30)
        self.name_entry.pack(pady=5)

        # Contact Number
        contact_label = ttk.Label(self, text="Contact Number:")
        contact_label.pack()

        self.contact_entry = ttk.Entry(self, width=30)
        self.contact_entry.pack(pady=5)

        # Register Button
        register_button = ttk.Button(
            self,
            text="Register",
            command=self.register
        )
        register_button.pack(pady=15)

        # Search Customer
        search_label = ttk.Label(self, text="Search Customer ID:")
        search_label.pack()

        self.search_entry = ttk.Entry(self, width=30)
        self.search_entry.pack(pady=5)

        search_button = ttk.Button(
            self,
            text="Search",
            command=self.search_customer
        )
        search_button.pack(pady=5)

        # Customer List
        self.customer_list = tk.Listbox(
            self,
            width=50,
            height=10
        )
        self.customer_list.pack(pady=10)

        self.load_customers()

    def register(self):
        name = self.name_entry.get().strip()
        contact = self.contact_entry.get().strip()

        if name == "" or contact == "":
            messagebox.showerror(
                "Error",
                "Please fill in all fields."
            )
            return

        if not contact.isdigit():
            messagebox.showerror(
                "Error",
                "Only numbers are acceptable."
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

        self.customer_list.insert(
            tk.END,
            f"{customer_id} - {name} - {contact}"
        )

        self.name_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)

        messagebox.showinfo(
            "Success",
            "Customer registered successfully!"
        )

    def save_customers(self):
        with open(
            "customers.csv",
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

    def load_customers(self):
        try:
            with open(
                "customers.csv",
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)
                self.customers = list(reader)

        except FileNotFoundError:
            self.customers = []

        # Restore the next available Customer ID
        self.next_customer_id = 1

        for customer in self.customers:
            number = int(customer["id"][1:])

            if number >= self.next_customer_id:
                self.next_customer_id = number + 1

            self.customer_list.insert(
                tk.END,
                f"{customer['id']} - "
                f"{customer['name']} - "
                f"{customer['contact']}"
            )

    def search_customer(self):
        search_id = self.search_entry.get().strip().upper()

        if search_id == "":
            messagebox.showerror(
                "Error",
                "Please enter a Customer ID."
            )
            return

        for customer in self.customers:
            if customer["id"] == search_id:

                messagebox.showinfo(
                    "Customer Found",
                    f"Customer ID: {customer['id']}\n"
                    f"Name: {customer['name']}\n"
                    f"Contact: {customer['contact']}"
                )
                return

        messagebox.showwarning(
            "Not Found",
            "Customer not found."
        )


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Service Assistant")
    root.geometry("900x600")

    page = CustomerPage(root)
    page.pack(fill="both", expand=True)

    root.mainloop()
