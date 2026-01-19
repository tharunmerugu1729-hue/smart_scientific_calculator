
# SMART SCIENTIFIC CALCULATOR USING TKINTER
import tkinter as tk
import math


class Calculator:
    def __init__(self, master):
        self.master = master
        master.title("Smart Scientific Calculator")
        master.geometry("360x520")
        master.config(bg="gray")
        master.resizable(False, False)

        self.equation = tk.StringVar()
        self.entry_value = ""
        self.mode = "DEG"

        # DISPLAY ENTRY
        tk.Entry(
            master,
            textvariable=self.equation,
            font=("Arial", 20),
            bd=10,
            width=22,
            justify="right"
        ).place(x=10, y=10)

        # DEG / RAD BUTTON TOGGLE BUTTON 
        tk.Button(
            master, text="DEG", width=5, height=2,
            command=self.toggle_mode
        ).place(x=10, y=70)

        # SCIENTIFIC BUTTONS
        self.create_button("sin", 70, 70)
        self.create_button("cos", 150, 70)
        self.create_button("tan", 230, 70)
        self.create_button("√", 310, 70)

        # NUMBER & OPERATOR BUTTONS
        buttons = [
            ('7', 10, 140), ('8', 90, 140), ('9', 170, 140), ('/', 250, 140),
            ('4', 10, 210), ('5', 90, 210), ('6', 170, 210), ('*', 250, 210),
            ('1', 10, 280), ('2', 90, 280), ('3', 170, 280), ('-', 250, 280),
            ('0', 10, 350), ('.', 90, 350), ('+', 170, 350), (')', 250, 350)
        ]

        for text, x, y in buttons:
            self.create_button(text, x, y)

        # CLEAR & EQUAL BUTTONS (BOTTOM)
        tk.Button(
            master, text='C', width=10, height=3,
            bg='tomato', command=self.clear
        ).place(x=10, y=410)

        tk.Button(
            master, text='=', width=10, height=3,
            bg='lightgreen', command=self.solve
        ).place(x=190, y=410)

    def create_button(self, value, x, y):
        tk.Button(
            self.master,
            text=value,
            width=7,
            height=3,
            command=lambda v=value: self.show(v)
        ).place(x=x, y=y)

    def show(self, value):
        if value == "√":
            self.entry_value += "math.sqrt("
        elif value in ("sin", "cos", "tan"):
            self.entry_value += value + "("
        else:
            self.entry_value += str(value)

        self.equation.set(self.entry_value)

    def clear(self):
        self.entry_value = ""
        self.equation.set("")

    def toggle_mode(self):
        self.mode = "RAD" if self.mode == "DEG" else "DEG"
        self.equation.set(self.mode)

    def solve(self):
        try:
            expression = self.entry_value

            if "sin" in expression:
                expression = expression.replace(
                    "sin(", "math.sin(math.radians(" if self.mode == "DEG" else "math.sin("
                )

            if "cos" in expression:
                expression = expression.replace(
                    "cos(", "math.cos(math.radians(" if self.mode == "DEG" else "math.cos("
                )

            if "tan" in expression:
                expression = expression.replace(
                    "tan(", "math.tan(math.radians(" if self.mode == "DEG" else "math.tan("
                )

            result = eval(expression)
            self.equation.set(result)
            self.entry_value = str(result)

        except:
            self.equation.set("Error")
            self.entry_value = ""


# RUN APP
root = tk.Tk()
Calculator(root)
root.mainloop()