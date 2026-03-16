from tkinter import *
from tkinter import ttk

sidem = Tk()

def outside():
    sidem.title("Pygalo")
    sidem.geometry("220x200")
    sidem.configure(background="#343561")
    sidem.resizable(False, False)






    lbl1 = Label(text = "Логин:", font = ("Times New Roman", 12), foreground = "#FDFDFC", background = "#343561")
    lbl1.place(x = 10, y = 34)
    ttk.Entry().place(anchor = "s", x = 110, y = 80,width = 212)

    lbl1 = Label(text = "Пароль:", font = ("Times New Roman", 12), foreground = "#FDFDFC", background = "#343561")
    lbl1.place(x = 10, y = 82)
    ttk.Entry().place(anchor = "s", x = 110, y = 130,width = 212)

    sidem.mainloop()
    return

def auth():
    lbl0 = Label(text = "Авторизация", font = ("Times New Roman", 20), foreground = "#FDFDFC", background = "#343561")
    lbl0.place(anchor = "n",x = 110, y = 0)

    bttn1 = Button(text = "Войти", font = ("Times New Roman", 12))
    bttn1.place(anchor = "s", x = 110, y = 180, width = 212)

    lbl2 = Label(text = "Создать аккаунт", font = ("Times New Roman", 8), foreground = "#FDFDFC", background = "#343561")
    lbl2.place(anchor = "s",x = 110, y = 200)

    lbl2.bind("<Button-1>", register)

    return

def register(event):
    lbl0 = Label(text = "Регистрация", font = ("Times New Roman", 20), foreground = "#FDFDFC", background = "#343561")
    lbl0.place(anchor = "n",x = 110, y = 0)

    bttn1 = Button(text = "Зарегистрироваться", font = ("Times New Roman", 12))
    bttn1.place(anchor = "s", x = 110, y = 180, width = 212)

    lbl2 = Label(text = "Войти", font = ("Times New Roman", 8), foreground = "#FDFDFC", background = "#343561")
    lbl2.place(anchor = "s",x = 110, y = 200)

    
    outside()
    return

auth()

class Auth:
    
    def __init__(self):

        self.window.main = Tk()
        
        self.window.main.title = "Pygalo"
        self.window.main.geometry("220x200")
        self.window.main.configure(background="#343561")
        self.window.main.resizable(False, False)

        self.login = IntVar()
        self.password = StringVar()

    #создает что-то базовое по типу полей ввода и т.д., что будет постоянно при различных режимах
    def create_ui(self):

        return
    
    #отвечает за режим авторизации
    def auth():

        return
    
    #отвечает за режим регистрации
    def register():

        return
    
    #отвечает за переключение режимов
    def switch_mode():

        return
    
    




        