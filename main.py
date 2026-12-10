#ChatGPT,Claude,Gemini teaching

from Module.GUI_login import LoginPage

import tkinter as tk #import library from outside
from tkinter import ttk,messagebox

#this is for it to look high res from here to there
import ctypes
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)# I search and saw some people use this for high res so I copy it. 
except Exception:
    pass

from Module.dashboard import DashboardPage
from Module.GUI_Customer import CustomerPage
from Module.GUI_Order import OrderPage
from Module.GUI_Tracking import TrackingPage
from Module.GUI_setting import SettingsPage
from Module.Summary_Report import SummaryPage  


class LaundryApp(tk.Tk):# Create a Class with parameter was tkinter.Tk . seem is inheritance

    def __init__(self): #define __init__ with parameter is self
        super().__init__() 
        #superclass,直接找到父类; and ____Dunder, special method. which is work directly without call function name. init是初始化
    
        # Window settings
        self.title("Laundry Service Assistant")
        self.geometry("1000x650")
        self.resizable(True, True)
        self.note()
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)
        
        
        # Main heading
        self.title_label = tk.Label( #set self title name to tkinter.label function
            self,
            text="Laundry Service Assistant", # set  title text
            font=("Arial", 22, "bold") #就...字体
        )
        self.title_label.pack(pady=30)#pady is size, I mean vertical interval       
    
    def note(self):
        # Create Notebook
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill='both',expand=True)
        
        # Create Pages
        self.dashboard = DashboardPage(self.notebook,self)
        self.customer = CustomerPage(self.notebook)
        self.order = OrderPage(self.notebook)   
        self.tracking = TrackingPage(self.notebook)
        self.settings = SettingsPage(self.notebook)
        self.summary = SummaryPage(self.notebook)


        # Add Pages to Notebook
        self.notebook.add(self.dashboard, text="Dashboard")
        self.notebook.add(self.customer, text="Customer")
        self.notebook.add(self.order, text="Order")
        self.notebook.add(self.tracking, text="Tracking")
        self.notebook.add(self.settings, text="Settings")
        self.notebook.add(self.summary, text="Summary")
        #add to notebook, which is the tab, and the text is the name of the tab. so it will show in the top of the window.

    def show_page(self, page):
        self.notebook.select(page)

    def on_tab_changed(self, event=None):
        selected = self.notebook.select()

        if selected == str(self.dashboard):
            self.dashboard.refresh_data()
        elif selected == str(self.order):
            self.order.refresh_data()
        elif selected == str(self.tracking):
            self.tracking.refresh_data()
        elif selected == str(self.summary):
            self.summary.refresh_data()


if __name__ == "__main__":
    login = LoginPage()
    login.mainloop()

    if login.success:
        app = LaundryApp()
        app.mainloop()
