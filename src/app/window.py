# Code for the tkinter window. (event-driven programming)
import ctypes
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from .manager import UrlManager
from .welcome import welcome_msg

DATA_FILE = Path(__file__).parent.parent / "data"

root = tk.Tk()

font_path = Path(__file__).parent.parent.parent / "assets" / "fonts" / "ndot-47-inspired-by-nothing.ttf"
ctypes.windll.gdi32.AddFontResourceExW(
    str(font_path),
    0x10,
    0
)

root.title('Startup Assistant')
root.geometry("1280x750")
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

style = ttk.Style()

style.configure(
    "Custom.TButton",
    font=("NDOT 47 (inspired by NOTHING)", 12, "bold"),
    foreground="black",
    padding=(20,10),
    relief="raised"
)

welcome_label = ttk.Label(root, text=welcome_msg(), font=("NDOT 47 (inspired by NOTHING)", 35))
welcome_label.grid(column=2, row=1, padx=10, pady=10, columnspan=3, rowspan=2)

# input fields for the urls information --- connected to the function handle_add_url which is connected to the button (Add +)
url_id = ttk.Entry(root, style="Custom.TButton")
url_id.grid(column=1, row=2, pady=10)

url_name = ttk.Entry(root, style="Custom.TButton")
url_name.grid(column=1, row=3, pady=10)

url_entry = ttk.Entry(root, style="Custom.TButton")
url_entry.grid(column=1, row=4, pady=10)

# main url manager
manager = UrlManager(DATA_FILE)

# handling errors for when the user tries to add urls
def handle_add_url():
    try:
        id_input = url_id.get()
        name_input = url_name.get()
        url_input = url_entry.get()

        manager.add_url(id_input, name_input, url_input)

        url_id.delete(0, tk.END)
        url_name.delete(0, tk.END)
        url_entry.delete(0, tk.END)

        messagebox.showinfo("Done", f"You have saved {name_input} successfully!")

    except ValueError as error:
        messagebox.showerror("Error", f"{error}")

    except KeyError as error:
        messagebox.showerror("Error", f"{error}")

# button to add new urls
add_button = ttk.Button(root, text="Add +", style="Custom.TButton", command=handle_add_url)
add_button.grid(column=1, row=1)

# Initialize the event cicles of tkinter.
def create_window():
    root.mainloop()

def update_welcome():
    welcome_label.config(text=welcome_msg())
    root.after(1000, update_welcome)
