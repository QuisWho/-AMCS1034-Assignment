import tkinter as tk
from tkinter import ttk, messagebox
try:
    from .theme import apply_theme
except ImportError:
    from theme import apply_theme

USERNAME = "admin"       
PASSWORD = "1234"
MAX_ATTEMPTS = 3


class LoginPage(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("LaundryCare - Login")
        self.geometry("520x650")
        self.resizable(False, False)
        apply_theme(self)

        self.attempts = 0
        self.success = False

        # Background
        self.configure(bg="#EEF3F8")

        # Main container
        main_frame = tk.Frame(
            self,
            bg="#EEF3F8"
        )
        main_frame.pack(fill="both", expand=True)

        # Brand section
        tk.Label(
            main_frame,
            text="LaundryCare",
            font=("Segoe UI", 25, "bold"),
            fg="#263B50",
            bg="#EEF3F8"
        ).pack(pady=(35, 5))

        tk.Label(
            main_frame,
            text="LAUNDRY SERVICE MANAGEMENT SYSTEM",
            font=("Segoe UI", 9),
            fg="#8293A5",
            bg="#EEF3F8"
        ).pack(pady=(0, 20))

        # Login Card
        card = tk.Frame(
            main_frame,
            bg="white",
            padx=35,
            pady=30,
            highlightbackground="#DCE4ED",
            highlightthickness=1
        )
        card.pack(padx=45, fill="x")

        tk.Label(
            card,
            text="Welcome Back",
            font=("Segoe UI", 20, "bold"),
            fg="#263B50",
            bg="white"
        ).pack(pady=(0, 5))

        tk.Label(
            card,
            text="Please login to continue",
            font=("Segoe UI", 10),
            fg="#8293A5",
            bg="white"
        ).pack(pady=(0, 25))

        # Username
        tk.Label(
            card,
            text="Username",
            font=("Segoe UI", 10, "bold"),
            fg="#40546A",
            bg="white"
        ).pack(anchor="w")

        self.user_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            relief="solid",
            bd=1
        )
        self.user_entry.pack(fill="x", ipady=8, pady=(6, 18))

        # Password
        tk.Label(
            card,
            text="Password",
            font=("Segoe UI", 10, "bold"),
            fg="#40546A",
            bg="white"
        ).pack(anchor="w")

        self.pass_entry = tk.Entry(
            card,
            font=("Segoe UI", 11),
            show="*",
            relief="solid",
            bd=1
        )
        self.pass_entry.pack(fill="x", ipady=8, pady=(6, 25))

        # Login Button
        tk.Button(
            card,
            text="Login",
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg="#3478D4",
            activebackground="#2865B5",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.check_login
        ).pack(fill="x", ipady=8)

        # Footer
        tk.Label(
            main_frame,
            text="STAFF ACCESS ONLY",
            font=("Segoe UI", 9, "bold"),
            fg="#8293A5",
            bg="#EEF3F8"
        ).pack(pady=25)

        self.bind("<Return>", lambda event: self.check_login())
        self.user_entry.focus()

    def check_login(self):
        username = self.user_entry.get().strip()
        password = self.pass_entry.get()

        if username == USERNAME and password == PASSWORD:  # 账号和密码都要对
            self.success = True
            self.destroy()  # 关掉登录窗口
            return

        self.attempts += 1
        left = MAX_ATTEMPTS - self.attempts  # 还剩几次机会
        if left > 0:
            messagebox.showerror(
                "Login failed",
                f"Wrong username or password. {left} attempt(s) left."
            )
            self.pass_entry.delete(0, tk.END)  # 清掉密码
        else:
            messagebox.showerror(
                "Login failed",
                "Too many attempts. The program will close."
            )
            self.destroy()
class OrderPage(tk.Toplevel):          # tk.Tk 换成 tk.Toplevel（主窗口弹出的副窗口）
    def __init__(self, parent):        # 多收一个 parent，就是主页
        super().__init__(parent)       # 把 parent 交给爸爸
        # ……其余原样不动

if __name__ == "__main__":
    LoginPage().mainloop()
    root = tk.Tk()
    root.withdraw()                    # 把临时主窗口藏起来
    page = OrderPage(root)
    root.wait_window(page)             # 等到订单页关掉
    root.destroy()