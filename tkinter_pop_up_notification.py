import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog  

root = tk.Tk()
root.withdraw()  # Hide the main window
name = simpledialog.askstring("Input", "Please enter your name:")

if name:
    messagebox.showinfo("Notification", f"Hello, {name}! Welcome to the notification system.")
else:
    messagebox.showwarning("Notification", "No name entered. Please try again.")
root.destroy()  # Close the main window after use