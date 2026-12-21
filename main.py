import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import database

database.init_db()
root=tk.Tk()
root.geometry("800x600")
root.title("Finance Tracker")
root.configure(bg="dark slate gray")
label=ttk.Label(root,text="Finance Tracker").pack()
form_frame=ttk.LabelFrame(root,text="Add Expense", padding=10)
form_frame.pack(fill="x",padx=15,pady=10)
table_frame=ttk.Frame(root)
table_frame.pack(fill="both",expand=True,padx=15,pady=10)


root.mainloop()