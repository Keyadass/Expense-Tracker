import os

DATA_FILE = "data/expenses.txt"

def save_expense(expense):
    with open(DATA_FILE, "a") as f:
        f.write(str(expense) + "\n")


def read_expenses():
    if not os.path.exists(DATA_FILE):
        return []

    expenses = []
    with open(DATA_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) == 3:
                amount, category, date = parts
                expenses.append((float(amount), category, date))
    return expenses
