"""
Expense Tracker
A simple command-line program to record and review your spending.
Data is saved in a file called expenses.json so it is kept between runs.
"""

import json
import os
from datetime import date

FILE_NAME = "expenses.json"


def load_expenses():
    """Read expenses from the file. Return an empty list if there is no file yet."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_expenses(expenses):
    """Write the list of expenses to the file."""
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    """Ask the user for details and add a new expense."""
    description = input("Description (e.g. lunch): ").strip()
    category = input("Category (e.g. food, school, fun): ").strip().lower()

    try:
        amount = float(input("Amount: $"))
    except ValueError:
        print("That is not a valid number. Expense not added.")
        return

    if amount <= 0:
        print("Amount must be more than 0. Expense not added.")
        return

    expense = {
        "date": str(date.today()),
        "description": description,
        "category": category,
        "amount": amount,
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added!")


def view_expenses(expenses):
    """Print every expense."""
    if not expenses:
        print("No expenses yet.")
        return

    print(f"\n{'#':<4}{'Date':<12}{'Category':<12}{'Amount':>9}  Description")
    print("-" * 55)
    for i, e in enumerate(expenses, start=1):
        print(f"{i:<4}{e['date']:<12}{e['category']:<12}${e['amount']:>8.2f}  {e['description']}")


def show_total(expenses):
    """Print the total spent, and the total for each category."""
    if not expenses:
        print("No expenses yet.")
        return

    total = sum(e["amount"] for e in expenses)
    print(f"\nTotal spent: ${total:.2f}")

    # Build a dictionary of category -> total
    by_category = {}
    for e in expenses:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]

    print("\nBy category:")
    for category, amount in sorted(by_category.items()):
        print(f"  {category}: ${amount:.2f}")


def filter_by_category(expenses):
    """Show only the expenses in one category."""
    category = input("Which category? ").strip().lower()
    matches = [e for e in expenses if e["category"] == category]

    if not matches:
        print(f"No expenses found in '{category}'.")
        return

    view_expenses(matches)
    print(f"\nTotal for {category}: ${sum(e['amount'] for e in matches):.2f}")


def delete_expense(expenses):
    """Remove an expense by its number."""
    view_expenses(expenses)
    if not expenses:
        return

    try:
        number = int(input("\nNumber to delete: "))
    except ValueError:
        print("Please enter a number.")
        return

    if 1 <= number <= len(expenses):
        removed = expenses.pop(number - 1)
        save_expenses(expenses)
        print(f"Deleted: {removed['description']}")
    else:
        print("That number is not in the list.")


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show totals")
        print("4. Filter by category")
        print("5. Delete an expense")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            filter_by_category(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
