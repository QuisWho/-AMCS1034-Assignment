#ChatGPT teaching
customers = []


def registration(customer_name,contact):

    customer_name = input("Enter your name")
    customer["Customer name"] = customer_name
    password = input("Enter contact")
    customer["contact"] = contact
    customer_id = "C" + str(len(customers) + 1).zfill(3)
    customer = {
        "Customer name":"",
        "contact": '',
        "CustomerID": ''
        }
    # Save dictionary into list
    customers.append(customer)


import tkinter as tk

class CustomerPage(tk.Frame):#like GPT say,创建页面区域
    def __init__(self, parent):
        super().__init__(parent)#initialize 父类的parent

        # Page title
        title = tk.Label(#依旧大字
            self,
            text="Customer Registration",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=20)

        # Customer Name
        name_label = tk.Label(self, text="Customer Name:")#依旧字
        name_label.pack()

        name_entry = tk.Entry(self, width=30)#可以输入文字的白框
        name_entry.pack(pady=5)

        # Contact Number
        contact_label = tk.Label(self, text="Contact Number:")
        contact_label.pack()

        contact_entry = tk.Entry(self, width=30)
        contact_entry.pack(pady=5)

        # Register Button
        register_button = tk.Button(#按钮 可以按
            self,
            text="Register"
        )
        register_button.pack(pady=15)


# Temporary test window
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Service Assistant")
    root.geometry("900x600")

    page = CustomerPage(root)#root是windows 大概。
    page.pack(fill="both", expand=True)#fill是什么，可以expand领域了

    root.mainloop()
