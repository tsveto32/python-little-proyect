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

root.title('Personal Startup Assistant')
root.geometry("1280x750")
root.resizable(False, False)
root.config(
    background="#ae6464"
)

style = ttk.Style()

style.configure(
    "Custom.TButton",
    font=("NDOT 47 (inspired by NOTHING)", 12, "bold"),
    foreground="black",
    background="#ae6464",
    padding=(20,10),
    relief="raised"
)

welcome_label = ttk.Label(root, text=welcome_msg(), font=("NDOT 47 (inspired by NOTHING)", 25), background="#ae6464")
welcome_label.pack(padx=10, pady=20)

# input fields for the urls information --- connected to the function handle_add_url which is connected to the button (Add +)
id_label = ttk.Label(root, text="Desired ID", font=("NDOT 47 (inspired by NOTHING)", 15), background="#ae6464")
id_label.pack()
url_id = ttk.Entry(root, style="Custom.TButton")
url_id.pack()

name_label = ttk.Label(root, text="Site Name", font=("NDOT 47 (inspired by NOTHING)", 15), background="#ae6464")
name_label.pack()
url_name = ttk.Entry(root, style="Custom.TButton")
url_name.pack()

url_label = ttk.Label(root, text="Site URL", font=("NDOT 47 (inspired by NOTHING)", 15), background="#ae6464")
url_label.pack()
url_entry = ttk.Entry(root, style="Custom.TButton")
url_entry.pack()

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
add_button = ttk.Button(root, text="Add", style="Custom.TButton", command=handle_add_url)
add_button.pack(pady=10)

# see saved urls window settings


def saved_urls():
    saved_urls_window = tk.Toplevel(root)
    saved_urls_window.title("Saved URLs")
    saved_urls_window.geometry("720x400")

    tree = ttk.Treeview(saved_urls_window, columns=("ID", "Name", "URL"), show="headings", height=10)
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("URL", text="URL")
    tree.column("ID", width=100)
    tree.column("Name", width=100)
    tree.column("URL", width=300)
    tree.pack()

    urls_dict = manager.get_urls()
    for url_id, url_data in urls_dict.items():
        tree.insert("", "end", values=(url_id, url_data["name"], url_data["url"]))

    def delete_saved():
        try:
            selected = tree.selection()[0]
            values = tree.item(selected, "values")
            tree.delete(selected)
            manager.remove_url(values[0])
        except IndexError as warning:
            messagebox.showwarning("Wanrning", f"Select an item first: {warning}")
        except KeyError as error:
            messagebox.showerror("Error", f"No ID found: {error}")

    delete_button = ttk.Button(saved_urls_window, text="Delete Selected", command=delete_saved)
    delete_button.pack(side="right", padx=20)

view_urls_button = ttk.Button(root, text="View saved URLs", command=saved_urls)
view_urls_button.pack(pady=20)

# Initialize the event cicles of tkinter.
def create_window():
    root.mainloop()

def update_welcome():
    welcome_label.config(text=welcome_msg())
    root.after(1000, update_welcome)
