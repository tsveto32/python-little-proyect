# Code for the tkinter window. (event-driven programming)
import tkinter as tk
from tkinter import ttk

from .welcome import welcome_msg

root = tk.Tk()

root.title('Startup Assistant')
root.geometry("1000x600")
root.resizable(False, False)

# Geometry Managers (pack and grid)
root.rowconfigure(0, weight=1)
root.rowconfigure(1, weight=1)
root.rowconfigure(2, weight=1)
root.rowconfigure(3, weight=1)
root.rowconfigure(4, weight=1)

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)
root.columnconfigure(2, weight=1)
root.columnconfigure(3, weight=1)
root.columnconfigure(4, weight=1)

welcome_label = ttk.Label(root, text=welcome_msg(), font=("Times New Roman", 35))
welcome_label.grid(column=2, row=1, padx=5, pady=5)

# Initialize the event cicles of tkinter.
def create_window():
    root.mainloop()
