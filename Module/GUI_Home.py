import tkinter as tk
from tkinter import ttk
try:
    from .theme import apply_theme
    from .GUI_Order import OrderPage
except ImportError:
    from theme import apply_theme
    from GUI_Order import OrderPage


class HomePage(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("LaundryCare")
        self.geometry("420x340")
        self.resizable(False, False)
        apply_theme(self)
        # Create the main frame and widgets
        frame = ttk.Frame(self, padding=30)
        frame.pack(fill="both", expand=True)#expand=True 让frame填满整个窗口

        ttk.Label(frame, text="LaundryCare", font=("Segoe UI", 20, "bold")).pack()
        ttk.Label(frame, text="Welcome, admin").pack(pady=(0, 20))

        ttk.Button(frame, text="Orders", command=self.open_orders).pack(fill="x", pady=5)
        # 之后：顾客、追踪、设置，各加一行一样的按钮
        ttk.Button(frame, text="Exit", command=self.destroy).pack(fill="x", pady=(20, 0))   # 空格 1

    def open_orders(self):
        OrderPage(self) # 弹出订单页，self 就是主页


if __name__ == "__main__":
    HomePage().mainloop()