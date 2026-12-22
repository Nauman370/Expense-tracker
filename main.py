import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import database

database.init_db()
root=tk.Tk()
root.geometry("800x600")
root.title("Finance Tracker")
root.configure(bg="dark slate gray")
label=ttk.Label(root,text="Finance Tracker")
label.pack(padx=25,pady=5)
form_frame=ttk.LabelFrame(root,text="Add Expense", padding=10)
form_frame.pack(fill="x",padx=15,pady=10)
table_frame=ttk.Frame(root)
table_frame.pack(fill="both",expand=True,padx=15,pady=10)
date=ttk.Label(form_frame,text="Date")
date.grid(row=0,column=0,padx=25)
category=ttk.Label(form_frame,text="Categories")
category.grid(row=0,column=1, padx=55)
item=ttk.Label(form_frame,text="item")
item.grid(row=0,column=2,padx=55)
rate=ttk.Label(form_frame,text="Price")
rate.grid(row=0,column=3,padx=55)
date_entry=tk.Entry(form_frame)
date_entry.grid(row=1,column=0,padx=25,pady=10)



root.mainloop()