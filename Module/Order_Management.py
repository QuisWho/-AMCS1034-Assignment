import tkinter as tk
from tkinter import ttk, messagebox

def add_order():
    name = name_entry.get().strip()
    if name == "":
        messagebox.showerror("Error", "Name cannot be empty")
        return
    print(name)
    name_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Demo")
root.geometry("320x180")

style = ttk.Style()
style.theme_use("clam")                       # 换主题
style.configure("TLabel", font=("Segoe UI", 11))
style.configure("TButton", font=("Segoe UI", 11), padding=6)

frame = ttk.Frame(root, padding=20)           # 外面留空白
frame.pack(fill="both", expand=True)

ttk.Label(frame, text="Customer name:").pack(anchor="w")
name_entry = ttk.Entry(frame, font=("Segoe UI", 11))
name_entry.pack(fill="x", pady=(5, 15))
ttk.Button(frame, text="Add", command=add_order).pack()

root.mainloop()