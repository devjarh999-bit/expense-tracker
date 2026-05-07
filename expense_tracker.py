import json
import os
from datetime import datetime

# file where all expenses will be saved
DATA_FILE = "expenses.json"


def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []  # return empty list if file doesn't exist yet


def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    print("\n--- Add New Expense ---")

    description = input("What did you spend on? ").strip()
    if not description:
        print("Description can't be empty!")
        return

    while True:
        try:
            amount = float(input("Amount (₹): "))
            if amount <= 0:
                print("Amount must be greater than 0")
            else:
                break
        except ValueError:
            print("Please enter a valid number")

    print("\nCategories: Food, Transport, Shopping, Entertainment, Bills, Other")
    category = input("Category: ").strip().capitalize()
    if category not in ["Food", "Transport", "Shopping", "Entertainment", "Bills", "Other"]:
        category = "Other"  # default if they type something weird

    expense = {
        "id": len(expenses) + 1,
        "description": description,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"\n✓ Added: {description} — ₹{amount:.2f} ({category})")


def view_all(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'ID':<5} {'Date':<12} {'Category':<14} {'Amount':<10} Description")
    print("-" * 60)

    total = 0
    for e in expenses:
        print(f"{e['id']:<5} {e['date']:<12} {e['category']:<14} ₹{e['amount']:<9.2f} {e['description']}")
        total += e['amount']

    print("-" * 60)
    print(f"{'TOTAL':<32} ₹{total:.2f}")


def view_by_category(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    # group by category
    summary = {}
    for e in expenses:
        cat = e["category"]
        if cat not in summary:
            summary[cat] = 0
        summary[cat] += e["amount"]

    print("\n--- Spending by Category ---")
    total = sum(summary.values())

    for cat, amount in sorted(summary.items(), key=lambda x: x[1], reverse=True):
        percent = (amount / total) * 100
        bar = "█" * int(percent / 5)  # simple text bar chart
        print(f"{cat:<15} ₹{amount:<8.2f} {bar} {percent:.1f}%")

    print(f"\nTotal spent: ₹{total:.2f}")


def delete_expense(expenses):
    view_all(expenses)
    if not expenses:
        return

    while True:
        try:
            expense_id = int(input("\nEnter ID to delete (0 to cancel): "))
            if expense_id == 0:
                return
            break
        except ValueError:
            print("Enter a valid number")

    original_len = len(expenses)
    expenses[:] = [e for e in expenses if e["id"] != expense_id]

    if len(expenses) < original_len:
        save_expenses(expenses)
        print("Expense deleted!")
    else:
        print("ID not found.")


def main():
    expenses = load_expenses()

    while True:
        print("\n" + "=" * 35)
        print("      💰 Expense Tracker")
        print("=" * 35)
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View by category")
        print("4. Delete expense")
        print("5. Exit")
        print("-" * 35)

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all(expenses)
        elif choice == "3":
            view_by_category(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            print("\nBye! Keep track of your spending 👋")
            break
        else:
            print("Invalid choice, try again")


if __name__ == "__main__":
    main()
