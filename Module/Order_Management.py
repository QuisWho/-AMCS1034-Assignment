 # Claude teaching
import tkinter as tk
import tkinter.messagebox

orders = []

class order(tk.Tk):

   def __init__(self):
    super().__init__()
    self.title("Laundry Service Assistant")
    self.geometry("900x600")
    self.resizable(False, False)
    
    # Main heading
    self.title_label = tk.Label( #set self title name to tkinter.label function
        self,
        text="Laundry Service Assistant - Order", # set  title text
        font=("Arial", 22, "bold") 
        )
    self.title_label.pack(pady=30)#pady is size, I mean vertical interval

    
