import tkinter as tk


class calculator:
    def __init__(self, master):
        self.master = master
        master.title("calculator")
        master.geometry("357x420")
        master.config(bg="gray")
        master.state("zoomed")  
        master.resizable(True, True) # Windows
        


        self.equation = tk.StringVar()
        self.entry_value = ""

        # DISPLAY
        tk.Entry(
            master,
            textvariable=self.equation,
            font=("Arial", 20),
            bd=10,
            insertwidth=2,
            width=200,
            borderwidth=4
        ).place(x=10, y=10)

        # BUTTONS
        self.create_button('(', 0, 60)
        self.create_button(')', 90, 60)
        self.create_button('%', 180, 60)
        self.create_button('/', 270, 60)

        self.create_button('7', 0, 125)
        self.create_button('8', 90, 125)
        self.create_button('9', 180, 125)
        self.create_button('*', 270, 125)

        self.create_button('4', 0, 200)
        self.create_button('5', 90, 200)
        self.create_button('6', 180, 200)
        self.create_button('-', 270, 200)

        self.create_button('1', 0, 275)
        self.create_button('2', 90, 275)
        self.create_button('3', 180, 275)
        self.create_button('+', 270, 275)

        self.create_button('0', 90, 350)
        self.create_button('.', 180, 350)

        tk.Button(
            master,
            width=11,
            height=4,
            text='=',
            bg='lightgreen',
            command=self.solve
        ).place(x=270, y=350)

        tk.Button(
            master,
            width=11,
            height=4,
            text='C',
            bg='tomato',
            command=self.clear
        ).place(x=0, y=350)

    def create_button(self, value, x, y):
        tk.Button(
            self.master,
            width=11,
            height=4,
            text=value,
            bg='white',
            command=lambda: self.show(value)
        ).place(x=x, y=y)

    def show(self, value):
        self.entry_value += str(value)
        self.equation.set(self.entry_value)

    def clear(self):
        self.entry_value = ""
        self.equation.set("")

    def solve(self):
        try:
            result = eval(self.entry_value)
            self.equation.set(result)
            self.entry_value = str(result)
        except:
            self.equation.set("Error")
            self.entry_value = ""
    


# RUN APP
root = tk.Tk()
calculator(root)
root.mainloop()
