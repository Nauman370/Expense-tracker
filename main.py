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
style=ttk.Style()
style.configure("D.TEntry",foreground="red")
date_entry=ttk.Entry(form_frame,style="D.TEntry")
date_entry.grid(row=1,column=0,padx=25,pady=10)

style.configure("I.TEntry",foreground="purple")
item_entry=ttk.Entry(form_frame,style="I.TEntry")
item_entry.grid(row=1,column=2,padx=25,pady=10)
style.configure("C.TEntry",foreground="blue")
category=ttk.Combobox(form_frame,width=25)
category["values"]=('Select the type of Expense',
                    'Lesiure',
                    'Food',
                    'Transport',
                    'Bills',
                    'Hobby',
                    'Other')
category.grid(column=1, row=1)
category.current("0")
style.configure("P.TEntry",foreground="seagreen")
price_entry=ttk.Entry(form_frame,style="P.TEntry")
price_entry.grid(row=1,column=3,padx=25,pady=10)
def onfocusout(event):
    value=price_entry.get()
    if value and  not value.endswith("$"):
        price_entry.delete(0,tk.END)
        price_entry.insert(0,f"{value}$")
price_entry.bind ("<FocusOut>",onfocusout)
price_entry.bind("<Return>",onfocusout)
def button_style():

    style.configure("E.TEntry",background= "yellow",foreground="skyblue")
add_expensebutton=ttk.Button(form_frame,text="Add Expense",command=)
add_expensebutton.grid(row=8,column=0,padx=10,pady=25 )



root.mainloop()