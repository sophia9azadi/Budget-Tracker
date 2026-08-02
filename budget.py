import json
import os
from datetime import date

BUDGET_FILE = "budget.json"

def set_budget():
    amount = float(input("Total budget for this period: "))
    days = int(input("How many days is this budget for? "))

    budget = {
        "amount": amount,
        "days": days,
        "start_date": str(date.today())
    }

    with open(BUDGET_FILE, "w", encoding="utf-8") as f:
        json.dump(budget, f, ensure_ascii=False, indent=2)

    print("Budget saved!")

def load_budget():
    if not os.path.exists(BUDGET_FILE):
        return None
    with open(BUDGET_FILE, "r", encoding="utf-8") as f:
        return json.load(f)