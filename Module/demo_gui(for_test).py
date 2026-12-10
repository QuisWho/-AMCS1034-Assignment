import tkinter as tk
from tkinter import ttk,messagebox


root = tk.Tk()
root.title("Demo")
root.geometry("480x270")

style = ttk.Style()
style.theme_use("clam")                       # 换主题
style.configure("TLabel", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 11), padding=6)

frame = ttk.Frame(root, padding=20)           # 外面留空白
frame.pack(fill="both", expand=True)

ttk.Label(frame, text="Customer name:").pack(anchor="w")
name_entry = ttk.Entry(frame, font=("Segoe UI", 11))
name_entry.pack(fill="x", pady=(5, 15))
ttk.Label(frame,text="Weight:").pack(anchor="w")
weight_entry = ttk.Entry(frame,font=("Segoe UI",11))
weight_entry.pack(fill='x',pady=(5,15))
ttk.Button(frame, text="Add", command=add_order).pack()


def create_customer_box(self):
    self.customer_box = ttk.Combobox(
            self,
            values=["C001 - Alice", "C002 - Bob"],
            state="readonly"
        )
    self.customer_box.pack()

root.mainloop()
