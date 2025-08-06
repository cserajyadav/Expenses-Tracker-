import csv
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

# File to store expenses
filename = "expenses.csv"

# Function to add an expense
def add_expense(date, category, amount, description):
    with open(filename, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    messagebox.showinfo("Success", f"Expense added: {description} - ${amount} on {date} ({category})")

# Function to view allexpenses
def view_expenses():
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            expenses = list(reader)
            if expenses:
                view_window = tk.Toplevel(root)
                view_window.title("View Expenses")
                tree = ttk.Treeview(view_window, columns=("Date", "Category", "Amount", "Description"), show="headings")
                tree.heading("Date", text="Date")
                tree.heading("Category", text="Category")
                tree.heading("Amount", text="Amount")
                tree.heading("Description", text="Description")
                
                for expense in expenses:
                    tree.insert("", "end", values=expense)
                
                tree.pack(fill="both", expand=True)
            else:
                messagebox.showinfo("No Data", "No expenses recorded yet.")
    except FileNotFoundError:
        messagebox.showinfo("No Data", "No expenses recorded yet.")

# Function to generate a summary for the month
def monthly_summary():
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            expenses = list(reader)
            if expenses:
                total_expense = 0
                category_expenses = {}

                for expense in expenses:
                    date, category, amount, description = expense
                    amount = float(amount)
                    total_expense += amount
                    if category in category_expenses:
                        category_expenses[category] += amount
                    else:
                        category_expenses[category] = amount

                summary_window = tk.Toplevel(root)
                summary_window.title("Monthly Summary")
                summary_text = tk.Text(summary_window, height=15, width=50)
                summary_text.insert("1.0", "Monthly Summary:\n" + "-" * 30 + "\n")
                for category, amount in category_expenses.items():
                    summary_text.insert("end", f"{category}: ${amount:.2f}\n")
                summary_text.insert("end", f"Total: ${total_expense:.2f}\n")
                summary_text.pack()
            else:
                messagebox.showinfo("No Data", "No expenses recorded yet.")
    except FileNotFoundError:
        messagebox.showinfo("No Data", "No expenses recorded yet.")

# Functionto handle adding expenses from the GUI
def add_expense_gui():
    date = datetime.now().strftime('%Y-%m-%d')
    category = category_entry.get()
    try:
        amount = float(amount_entry.get())
        description = description_entry.get()
        add_expense(date, category, amount, description)
        category_entry.delete(0, 'end')
        amount_entry.delete(0, 'end')
        description_entry.delete(0, 'end')
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid amount.")

# Setting upthe main GUI window
root = tk.Tk()
root.title("Expense Tracker")

# Labelsand Entry widgets for adding expenses
tk.Label(root, text="Category:").grid(row=0, column=0, padx=10, pady=5)
category_entry = tk.Entry(root)
category_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Amount:").grid(row=1, column=0, padx=10, pady=5)
amount_entry = tk.Entry(root)
amount_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Description:").grid(row=2, column=0, padx=10, pady=5)
description_entry = tk.Entry(root)
description_entry.grid(row=2, column=1, padx=10, pady=5)

# Buttonsor each feature
add_button = tk.Button(root, text="Add Expense", command=add_expense_gui)
add_button.grid(row=3, column=0, columnspan=2, pady=10)

view_button = tk.Button(root, text="View Expenses", command=view_expenses)
view_button.grid(row=4, column=0, columnspan=2, pady=5)

summary_button = tk.Button(root, text="Monthly Summary", command=monthly_summary)
summary_button.grid(row=5, column=0, columnspan=2, pady=5)

# Run theTkinter main loop
root.mainloop()