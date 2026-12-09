#ChatGPT,Claude,Gemini teaching

from Module.GUI_login import LoginPage

import tkinter as tk #import library from outside

#this is for it to look high res from here to there
import ctypes
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)# I search and saw some people use this for high res so I copy it. 
except Exception:
    pass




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



if __name__ == "__main__":# __name__ 实际上可以跑，如果是直接运行 __name__ 会变成 __main__, 如果是从其他地方import则会变成文件名字
    login = LoginPage()
    login.mainloop()              # 登录窗口关掉，这一行才会结束
    if login.success:
        print("Login OK")         # 之后这里换成主页