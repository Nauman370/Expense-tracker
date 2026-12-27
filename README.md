<img width="1366" height="768" alt="Screenshot 2026-12-28 024854" src="https://github.com/user-attachments/assets/a26dc83f-c818-43cf-a203-69c37c261d8f" />
# Expense-tracker


💰 Finance Tracker

A modern, multi-tab desktop Expense & Budget Tracker built with Python, CustomTkinter, SQLite, and Matplotlib. Track daily expenses, filter transactions in real time, visualize category spending, and monitor monthly budget limits with visual progress bars and alerts.

✨ Features

• Full Expense CRUD: Add, view, click-to-edit, update, and delete expenses with color-coded category rows (Leisure, Food, Transport, Bills, Hobby, Other).
• Real-Time Search & Filtering: Filter transactions dynamically by item keyword (SQL LIKE) and category, with automatic recalculation of total spending.
• Interactive Analytics Tab: Embedded Matplotlib bar chart (FigureCanvasTkAgg) that automatically updates whenever expenses are added, edited, or deleted.
• Monthly Budget Limits & Alerts: Set category-specific budgets, monitor spending via ttk.Progressbar meters, and receive reminder alerts at 80%, 90%, and 100% usage.
• Dark & Light Mode Toggle: Switch themes live with a built-in CTkSwitch.

🛠️ Tech Stack

• Language: Python 3
• GUI Framework: CustomTkinter & Tkinter (ttk)
• Database: SQLite3
• Data Visualization: Matplotlib
• Packaging: PyInstaller (.exe build support)

🚀 Getting Started


1. Clone the Repository

bash
git clone https://github.com<your-username>/Expense-tracker.git
cd Expense-tracker
2. Install Dependencies

bash
pip install customtkinter matplotlib

3. Run the Application

bash
python main.py

📦 Building a Standalone Windows .exe

To compile the app into a single windowed executable:
pip install pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --collect-all customtkinter --name "FinanceTracker" main.py
Your standalone executable will be generated inside the dist/ folder as FinanceTracker.exe.

📂 Project Structure
* `main.py` — CustomTkinter multi-tab UI, event handlers, Matplotlib chart, and budget progress bars
* `database.py` — SQLite3 connection, table setup, and CRUD / search / category summary queries
* `README.md` — Project documentation
