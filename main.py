import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import customtkinter as ctk
import database
database.init_db()
database.budgets()
root=ctk.CTk()
root.geometry("800x600")
root.title("Finance Tracker")
root.configure(bg="#74789E")
ctk.set_default_color_theme("dark-blue")
label=ctk.CTkLabel(root,text="Finance Tracker")
label.pack(padx=5,pady=3)
style=ttk.Style()
style.theme_use("clam")
switch=0
def theme_toggle():
    switch=theme_switch.get()
    if switch==1:
        ctk.set_appearance_mode("dark")
        theme_label.configure(text="dark")

    if switch==0:
        ctk.set_appearance_mode("light")
        theme_label.configure(text="light")
header_frame=ctk.CTkFrame(root,height=50,fg_color="transparent")
header_frame.pack(fill="both",padx=10,pady=5)
theme_label=ctk.CTkLabel(header_frame)
theme_label.pack(side="left",padx=10)
theme_switch=ctk.CTkSwitch(header_frame,command=theme_toggle)
theme_switch.pack(side="right",padx=10)
notebook=ctk.CTkTabview(root)
maintab = notebook.add("Tracker")
charts = notebook.add("Expenses")
budget_tab = notebook.add("Budget")
chartsframe=ctk.CTkFrame(charts)
chartsframe.pack(fill="both",expand=True,padx=5,pady=5)
def refresh_progress():
    for widgets in progress_frame.winfo_children():
        widgets.destroy()
    spent_dict=dict(database.category_sum())
    budget=database.get_budget()
    for category,limit_budget in budget:
        spent=spent_dict.get(category,0.0)
        if limit_budget>0:
            percent=(spent/limit_budget)*100
        spent_budget=ctk.CTkLabel(progress_frame,text=f"category:{category},spent:${spent:.2f},budget:${limit_budget:.2f},how much %spent{percent:.3f}",)
        spent_budget.pack(fill="both",pady=25)
        budget_left=ttk.Progressbar(progress_frame,orient="horizontal",maximum=100,length=300,mode="determinate",value=min(percent,100))
        budget_left.pack(padx=10)
        if percent==100:
            messagebox.showinfo("reminder","Budget completed")
        if 80<percent<90:
            messagebox.showinfo("reminder","20% budget left")
        if 90<percent<100:
            messagebox.showinfo("reminder","10% budget left")

        
def chart():
        for widget in chartsframe.winfo_children():
            widget.destroy()
        data=database.category_sum()
        category=[]
        total=[]
        for row in data:
            category.append(row[0])
            total.append(row[1])
        fig = Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)
        ax.bar(category,total)
        canvas=FigureCanvasTkAgg(fig,chartsframe)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
budget_frame=ctk.CTkFrame(budget_tab)
budget_frame.pack(fill="x",padx=30,pady=15)
budget_label=ctk.CTkLabel(budget_frame,text="Enter Your Budget")
budget_label.grid(row=0,column=0)

progress_frame=ctk.CTkFrame(budget_tab)
progress_frame.pack(fill="x",padx=15,pady=10)
notebook.pack(fill="both",expand=True,padx=5,pady=5)
category_budget=ttk.Combobox(budget_frame,width=35)
category_budget["values"]=('Select the type of Expense',
                    'Lesiure',
                    'Food',
                    'Transport',
                    'Bills',
                    'Hobby',
                    'Other')
category_budget.current(0)
category_budget.grid(row=0,column=1)
category_budget.state(["readonly"])
style.configure("B.TEntry",foreground="Dark Green")
budget_entry=ctk.CTkEntry(budget_frame,placeholder_text="Enter the budget:",text_color="dark green",)
budget_entry.grid(row=0,column=4)

form_frame=ctk.CTkFrame(maintab,corner_radius=10,border_width=2)
form_frame.pack(fill="x",padx=15,pady=10)
date_label=ctk.CTkLabel(form_frame,text="Date")
date_label.grid(row=0,column=0,padx=25)
item=ctk.CTkLabel(form_frame,text="item")
item.grid(row=0,column=2,padx=55)
rate=ctk.CTkLabel(form_frame,text="Price")
rate.grid(row=0,column=3,padx=55)
style.configure("D.TEntry",foreground="red")
date_entry=ctk.CTkEntry(form_frame,text_color="red")
date_entry.grid(row=1,column=0,padx=25,pady=10)
style.configure("I.TEntry",foreground="purple")
item_entry=ctk.CTkEntry(form_frame,text_color="purple")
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
category.state(["readonly"])
style.configure("P.TEntry",foreground="seagreen")
price_entry=ctk.CTkEntry(form_frame,text_color="seagreen")
price_entry.grid(row=1,column=3,padx=25,pady=10)
style.configure("W.TEntry",foreground="seagreen")
dollar_label=ctk.CTkLabel(form_frame,text="$")
dollar_label.grid(row=1,column=4)
selected_expense=None
filter_frame=ctk.CTkFrame(maintab,border_width=2,corner_radius=10)
filter_frame.pack(padx=20,pady=15)
item_label=ctk.CTkLabel(filter_frame,text="Search Item")
item_label.grid(row=0,column=0)

def apply_filter():
    search=search_entry.get().strip()
    category_f=category_box.get()
    filtered=database.filter_expenses(search,category_f)
    refresh_table(filtered)
def reset_filter():
    search_entry.delete(0,tk.END)
    category_box.current(0)
    refresh_table()

search_entry=ctk.CTkEntry(filter_frame,width=250)
search_entry.grid(row=1,column=0)
category_label=ctk.CTkLabel(filter_frame,text="Search the Category")
category_label.grid(row=0,column=2)
category_box=ttk.Combobox(filter_frame,width=25)
category_box["values"]=('All',
                    'Lesiure',
                    'Food',
                    'Transport',
                    'Bills',
                    'Hobby',
                    'Other')
category_box.grid(row=1,column=2)
category_box.current(0)
category_box.state(["readonly"])
style.configure("R.TButton",foreground="indigo")
reset_button=ctk.CTkButton(filter_frame,text="Reset",text_color="indigo",command=reset_filter)
reset_button.grid(row=0,column=3)
style.configure("F.TButton",foreground="Dark Violet")
filter_button=ctk.CTkButton(filter_frame,text="Filter",text_color="dark violet",command=apply_filter)
filter_button.grid(row=0,column=4)
table_frame=ctk.CTkFrame(maintab)
table_frame.rowconfigure(0,weight=1)
table_frame.columnconfigure(0,weight=1)
table_frame.pack(fill="both",padx=15,pady=10)
tree_table=ttk.Treeview(table_frame,selectmode="browse")
tree_table.grid(row=0,column=0,sticky="nsew")
tree_vertical=ttk.Scrollbar(table_frame,orient="vertical",command=tree_table.yview)
tree_vertical.grid(row=0,column=1,sticky="ns")
tree_table.configure(yscrollcommand=tree_vertical.set)
tree_table["columns"]=('id',"date","category","item","price")
tree_table.column("id",width=40,anchor="w")
tree_table.column("date",width=120,anchor="w")
tree_table.column("category",width=180,anchor="w")
tree_table.column("item",width=180,anchor="w")
tree_table.column("price",width=180,anchor="w")

tree_table.heading("id",text="S.No")
tree_table.heading("date",text="Date of Entry")
tree_table.heading("category",text="Category")
tree_table.heading("item",text="item")
tree_table.heading("price",text="Cost")

tree_table.tag_configure("Lesiure",foreground="seagreen")
tree_table.tag_configure("Bills",foreground="MediumPurple")
tree_table.tag_configure("Hobby",foreground="DarkOliveGreen")
tree_table.tag_configure("Food",foreground="salmon")
tree_table.tag_configure("Transport",foreground="BlueViolet")
tree_table.tag_configure("Other",foreground="blue4")

tree_table["show"]=["headings"]

bottom_frame=ctk.CTkFrame(maintab)
bottom_frame.pack(fill="x",padx=15,pady=5)
def refresh_table(rows=None):
    global total
    entries=tree_table.get_children()
    for entry in entries:
        tree_table.delete(entry)
    if rows is None:

        rows=database.get_expenses()
    total=0.0
    for row in rows:
        try:
            total+=float(row[4])
        except ValueError:
            pass
        tree_table.insert("",tk.END,values=row,tags=(row[2],))
    total_label.configure(text=f"Total:{total}")
    chart()
    refresh_progress()

def addbutton():
    date_value=date_entry.get()
    category_value=category.get()
    item_value=item_entry.get()
    price_value=price_entry.get()
    if not date_value:
        messagebox.showerror( "Error" ,"Please Enter a Date")
        return
    if category_value=='Select the type of Expense':
        messagebox.showerror( "Error" ,"Please Select a Category")
        return
    if not item_value:
        messagebox.showerror( "Error" ,"Please enter the item you bought")
        return
    if not price_value:
        messagebox.showerror( "Error" ,"Please enter the price of the item you bought")
        return
    database.add_expense(date_value,category_value,item_value,price_value)
    date_entry.delete(0,tk.END)
    category.current(0)
    item_entry.delete(0,tk.END)
    price_entry.delete(0,tk.END)
    category.current(0)
    refresh_table()
style.configure("E.TButton",fieldbackground= "yellow",foreground="darkblue")
add_expensebutton=ctk.CTkButton(form_frame,text="Add Expense",text_color="darkblue",command=addbutton)
add_expensebutton.grid(row=8,column=0,padx=10,pady=25 )
def delete():
    selected=tree_table.selection()
    if not selected:
        messagebox.showerror("Warning","Select a Row")
        return
    row_data=tree_table.item(selected[0])["values"]
    expense_id=row_data[0]
    database.delete_expense(expense_id)
    refresh_table()
delete_btn=ctk.CTkButton(bottom_frame,text="Delete",command=delete)
delete_btn.pack(side=tk.LEFT)
def edit(event):
    global selected_expense
    selected=tree_table.selection()
    if not selected:
        return
    row_data=tree_table.item(selected[0])["values"]
    selected_expense=row_data[0]
    date_entry.delete(0,tk.END)
    item_entry.delete(0,tk.END)
    price_entry.delete(0,tk.END)
    date_entry.insert(0,row_data[1])
    category.set(row_data[2])
    item_entry.insert(0,row_data[3])
    price_entry.insert(0,row_data[4])
tree_table.bind("<<TreeviewSelect>>",edit)

def addbudget():
    category_value=category_budget.get()
    budget_value=budget_entry.get()
    if category_value=='Select the type of Expense':
        messagebox.showerror("Warning","Category not selected")
        return()
    if not budget_value:
        messagebox.showerror("Warning","Enter your budget")
        return()
    database.enter_budget(category_value,budget_value)
    category_budget.current(0)
    budget_entry.delete(0,tk.END)
    refresh_progress()
budget_button=ctk.CTkButton(budget_frame,text="Submit",text_color="#C8A2C8",command=addbudget)
budget_button.grid(row=2,column=4)
def update():
    global selected_expense
    if selected_expense is not None:
        date_value=date_entry.get()
        category_value=category.get()
        item_value=item_entry.get()
        price_value=price_entry.get()
        database.update_expense(selected_expense,date_value,category_value,item_value,price_value)


        selected_expense=None
    else:
        messagebox.showerror("Warning","Select a row")
        return

    refresh_table()

update_btn=ctk.CTkButton(bottom_frame,text="update",command=update)
update_btn.pack(side=tk.RIGHT)

total_label=ctk.CTkLabel(bottom_frame,text=" total=0.0$")
total_label.place(relx=0.5,rely=0.2)
refresh_table()
root.mainloop()