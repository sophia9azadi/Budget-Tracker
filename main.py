import json
import os
from datetime import date
from budget import set_budget, load_budget

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)

def add_expense():
    amount = float(input("Amount spent: "))
    description = input("Description: ")
    category = input("Category (food/fun/transport/...): ")

    expense = {
        "amount": amount,
        "description": description,
        "category": category,
        "date": str(date.today())
    }

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense saved!")

def show_report():
    expenses = load_expenses()
    total_spent = sum(e["amount"] for e in expenses)

    budget = load_budget()
    if budget is None:
        print("No budget set yet. Please set a budget first.")
        return

    remaining = budget["amount"] - total_spent
    print(f"Total budget: {budget['amount']}")
    print(f"Total spent: {total_spent}")
    print(f"Remaining: {remaining}")

def main():
    while True:
        print("\n--- Budget Tracker ---")
        print("1. Add expense")
        print("2. Set budget")
        print("3. Show report")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            set_budget()
        elif choice == "3":
            show_report()
        elif choice == "4":
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()