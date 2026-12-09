#ChatGPT,Claude,Gemini teaching

from Module.GUI_login import LoginPage

import tkinter as tk #import library from outside

#this is for it to look high res from here to there
import ctypes
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)# I search and saw some people use this for high res so I copy it. 
except Exception:
    pass
try:
    from .Module.GUI_Home import HomePage
except ImportError:
    from Module.GUI_Home import HomePage



class LaundryApp(tk.Tk):# Create a Class with parameter was tkinter.Tk . seem is inheritance

    def __init__(self): #define __init__ with parameter is self
        super().__init__() 
        #superclass,直接找到父类; and ____Dunder, special method. which is work directly without call function name. init是初始化

        # Window settings
        self.title("Laundry Service Assistant")
        self.geometry("900x600")
        self.resizable(False, False)

        # Main heading
        self.title_label = tk.Label( #set self title name to tkinter.label function
            self,
            text="Laundry Service Assistant", # set  title text
            font=("Arial", 22, "bold") #就...字体
        )
        self.title_label.pack(pady=30)#pady is size, I mean vertical interval

        # Welcome message
        self.welcome_label = tk.Label(#create welcome label with use tkinter label function
            self,
            text="Welcome to the Laundry Management System",
            font=("Arial", 14) 
        )
        self.welcome_label.pack(pady=10)# pack to make that alllll to one.


if __name__ == "__main__":
    login = LoginPage()
    login.mainloop()
    if login.success:
        HomePage().mainloop()