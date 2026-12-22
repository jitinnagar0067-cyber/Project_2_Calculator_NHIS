"""
NextHikes IT Solutions
Project 2: Building Basic Calculator (Tkinter GUI)

Features:
  - Display screen (Entry) for expression and result
  - Buttons for digits 0-9 and + - * /
  - '=' evaluates the expression, 'c' clears the screen
"""

import tkinter as tk
from tkinter import messagebox


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.resizable(False, False)

        # Equation display area (screen)
        self.screen = tk.Entry(root, width=28, font=("Arial", 16),
                               bd=4, relief="sunken", justify="right")
        self.screen.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

        # Button layout (same as the expected design)
        buttons = [
            ["7", "8", "9", "+"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "*"],
            ["c", "0", "=", "/"],
        ]

        for r, row in enumerate(buttons, start=1):
            for c, text in enumerate(row):
                btn = tk.Button(root, text=text, width=8, height=2,
                                font=("Arial", 11),
                                command=lambda t=text: self.on_click(t))
                btn.grid(row=r, column=c)

        # Allow keyboard input as a bonus
        self.root.bind("<Return>", lambda e: self.calculate())
        self.root.bind("<BackSpace>", lambda e: self.backspace())
        self.root.bind("<Escape>", lambda e: self.clear())

    def on_click(self, value):
        if value == "c":
            self.clear()
        elif value == "=":
            self.calculate()
        else:
            self.screen.insert(tk.END, value)

    def clear(self):
        self.screen.delete(0, tk.END)

    def backspace(self):
        self.screen.delete(len(self.screen.get()) - 1, tk.END)

    def calculate(self):
        expression = self.screen.get().strip()
        if not expression:
            return
        # Allow only digits, operators, dot and brackets (safe eval)
        if any(ch not in "0123456789+-*/.() " for ch in expression):
            messagebox.showerror("Error", "Invalid input")
            return
        try:
            result = eval(expression)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.clear()
            self.screen.insert(0, str(result))
        except ZeroDivisionError:
            messagebox.showerror("Error", "Cannot divide by zero")
            self.clear()
        except Exception:
            messagebox.showerror("Error", "Invalid expression")
            self.clear()


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
