#ChatGPT teaching
import tkinter as tk
from tkinter import messagebox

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
        
        self.customers = []
        self.next_customer_id = 1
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

        self.name_entry = tk.Entry(self, width=30)#可以输入文字的白框
        self.name_entry.pack(pady=5)

        # Contact Number
        contact_label = tk.Label(self, text="Contact Number:")
        contact_label.pack()

        self.contact_entry = tk.Entry(self, width=30)
        self.contact_entry.pack(pady=5)

        # Register Button
        register_button = tk.Button(#按钮 可以按
            self,
            text="Register",
            command=self.register
        )
        register_button.pack(pady=15)

        self.customer_list = tk.Listbox(self, width=50, height=10)
        self.customer_list.pack(pady=10)        

    
    def register(self):
        name = self.name_entry.get()
        contact = self.contact_entry.get()

        if name == "" or contact == "":
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        if not contact.isdigit():
            messagebox.showerror("Error", "Only numbers are acceptable")
            return
        customer_id = f"C{self.next_customer_id:03d}"
        self.next_customer_id += 1
        customer = {
            "id": customer_id,
            "name": name,
            "contact": contact
        }

        self.customers.append(customer)

        self.customer_list.insert(
            tk.END,
            f"{customer_id} - {name} - {contact}"
        )
        self.name_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)



# Temporary test window
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Laundry Service Assistant")
    root.geometry("900x600")

    page = CustomerPage(root)#root是windows 大概。
    page.pack(fill="both", expand=True)#fill是什么，可以expand领域了

    root.mainloop()
