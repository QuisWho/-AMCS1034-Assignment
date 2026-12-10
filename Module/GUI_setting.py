
import tkinter as tk
from tkinter import ttk, messagebox

try:
    from .theme import apply_theme
    from .Setting_management import load_settings, save_settings
except ImportError:
    from theme import apply_theme
    from Setting_management import load_settings, save_settings


class SettingsPage(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, padding=20)
        apply_theme(self)

        self.price_entries = {}

        # Page title
        ttk.Label(
            self,
            text="Business Settings",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", pady=(0, 20))

        # Price settings
        self.price_frame = ttk.LabelFrame(
            self,
            text="Service Pricing (RM)",
            padding=15
        )
        self.price_frame.pack(fill="x", padx=10)

        self.load_form(self.price_frame)


        # Buttons
        button_frame = ttk.Frame(self)
        button_frame.pack(fill="x", padx=10, pady=20)

        ttk.Button(
            button_frame,
            text="Save Changes",
            style="Primary.TButton",
            command=self.save_changes
        ).pack(side="left", padx=5)

        ttk.Button(
            button_frame,
            text="Reload",
            command=self.refresh_data
        ).pack(side="left", padx=5)

    def load_form(self, parent):
        settings = load_settings()

        for row, (name, price) in enumerate(settings.items()):
            ttk.Label(
                parent,
                text=name,
                width=18
            ).grid(row=row, column=0, sticky="w", pady=8)

            entry = ttk.Entry(parent, width=15)
            entry.insert(0, str(price))
            entry.grid(row=row, column=1, sticky="w", pady=8)#grid 是 Tkinter 中的一个布局管理器，用于将小部件放置在网格中。通过调用 entry.grid(...),将输入框放置在指定的行和列上，并设置对齐方式和间距。

            self.price_entries[name] = entry

    def refresh_data(self):
        for widget in self.price_frame.winfo_children():
            widget.destroy()

        self.price_entries.clear()

        self.load_form(self.price_frame)

    def save_changes(self):
        settings = {}

        try:
            for name, entry in self.price_entries.items():
                price = float(entry.get().strip())

                if price < 0 or price != price or price == float("inf"):
                    raise ValueError

                settings[name] = price

        except ValueError:
            messagebox.showerror(
                "Invalid Price",
                "Please enter valid prices (0 or above)."
            )
            return

        try:
            save_settings(settings)
        except OSError as error:
            messagebox.showerror("File Error", str(error))
            return

        messagebox.showinfo(
            "Success",
            "Settings saved successfully!"
        )


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Service Assistant - Settings")
    root.geometry("700x600")

    app = SettingsPage(root)
    app.pack(fill="both", expand=True)

    root.mainloop()
