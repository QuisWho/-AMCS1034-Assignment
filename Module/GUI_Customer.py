
import tkinter as tk
from tkinter import ttk, messagebox


class CustomerPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.configure(bg="#F1F5F9")

        # Page title
        title = tk.Label(
            self,
            text="Customer Management",
            font=("Segoe UI", 22, "bold"),
            bg="#F1F5F9",
            fg="#172D4D"
        )
        title.pack(anchor="w", padx=30, pady=(25, 5))

        subtitle = tk.Label(
            self,
            text="Manage customer information and records",
            font=("Segoe UI", 10),
            bg="#F1F5F9",
            fg="#64748B"
        )
        subtitle.pack(anchor="w", padx=30)

        # Main content
        content = tk.Frame(self, bg="white")
        content.pack(fill="both", expand=True, padx=30, pady=25)

        tk.Label(
            content,
            text="Customer Registration",
            font=("Segoe UI", 15, "bold"),
            bg="white",
            fg="#172D4D"
        ).pack(anchor="w", padx=20, pady=20)


if __name__ == "__main__":
    root = tk.Tk()
    root.title("LaundryCare")
    root.geometry("1000x650")
    root.configure(bg="#F1F5F9")

    page = CustomerPage(root)
    page.pack(fill="both", expand=True)

    root.mainloop()
