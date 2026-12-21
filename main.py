import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
import database

database.init_db()
root=tk.Tk()
root.title("Finance Tracker")
root.mainloop()