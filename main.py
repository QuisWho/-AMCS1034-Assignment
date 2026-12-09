#ChatGPT,Claude,Gemini teaching

import GUI_login,theme 
from GUI_login import LoginPage

if __name__ == "__main__":
    login = LoginPage()
    login.mainloop()              # 登录窗口关掉，这一行才会结束
    if login.success:
        print("Login OK")         # 之后这里换成主页