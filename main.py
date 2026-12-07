<<<<<<< HEAD

import tkinter as tk #import library from outside


class LaundryApp(tk.Tk):# Create a Class with parameter was tkinter.Tk

    def __init__(self): #define __init__ with parameter is self
        super().__init__() #I don't know, what is super, init is function the code we define just now

        # Window settings
        self.title("Laundry Service Assistant")#self... I guess it was tkinter thing but I don't know.
        self.geometry("900x600")
        self.resizable(False, False)

        # Main heading
        self.title_label = tk.Label( #set self title name to tkinter.label function
            self,# I don't know
            text="Laundry Service Assistant", # set  title text
            font=("Arial", 22, "bold") #with what format
        )
        self.title_label.pack(pady=30)#pady is size If i am not wrong memory

        # Welcome message
        self.welcome_label = tk.Label(#create welcome label with use tkinter label function
            self,
            text="Welcome to the Laundry Management System",
            font=("Arial", 14)
        )
        self.welcome_label.pack(pady=10)


if __name__ == "__main__":# I don't know, what is __ mean
    app = LaundryApp() #set app as laundryapp so we can run.
    app.mainloop() #I don't know is this loop?

=======

import tkinter as tk #import library from outside


class LaundryApp(tk.Tk):# Create a Class with parameter was tkinter.Tk

    def __init__(self): #define __init__ with parameter is self
        super().__init__() #I don't know, what is super, init is function the code we define just now

        # Window settings
        self.title("Laundry Service Assistant")#self... I guess it was tkinter thing but I don't know.
        self.geometry("900x600")
        self.resizable(False, False)

        # Main heading
        self.title_label = tk.Label( #set self title name to tkinter.label function
            self,# I don't know
            text="Laundry Service Assistant", # set  title text
            font=("Arial", 22, "bold") #with what format
        )
        self.title_label.pack(pady=30)#pady is size If i am not wrong memory

        # Welcome message
        self.welcome_label = tk.Label(#create welcome label with use tkinter label function
            self,
            text="Welcome to the Laundry Management System",
            font=("Arial", 14)
        )
        self.welcome_label.pack(pady=10)


if __name__ == "__main__":# I don't know, what is __ mean
    app = LaundryApp() #set app as laundryapp so we can run.
    app.mainloop() #I don't know is this loop?

>>>>>>> 5d71ee14b18267aaf4279be675a07cb718c303f5
