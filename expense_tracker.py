import csv
import os
from datetime import date

FILENAME = "expenses.csv"
FIELDS = ["date", "category", "amount", "note"]


def init_file():
    """Create the CSV file with headers if it doesn't exist yet."""
    if not os.path.exists(FILENAME):
        with open(FILENAME, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


def add_expense():
    category = input("Category (e.g. food, travel, bills): ").strip()
    while True:
        amount_str = input("Amount: ").strip()
        try:
            amount = float(amount_str)
            break
        except ValueError:
            print("Please enter a valid number.")
    note = input("Note (optional): ").strip()

    with open(FILENAME, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow({
            "date": date.today().isoformat(),
            "category": category,
            "amount": amount,
            "note": note,
        })
    print("Expense added!\n")


def view_expenses():
    if not os.path.exists(FILENAME):
        print("No expenses recorded yet.\n")
        return

    with open(FILENAME, "r", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print("No expenses recorded yet.\n")
        return

    print(f"\n{'Date':<12}{'Category':<15}{'Amount':<10}Note")
    print("-" * 50)
    total = 0.0
    for row in rows:
        amt = float(row["amount"])
        total += amt
        print(f"{row['date']:<12}{row['category']:<15}{amt:<10.2f}{row['note']}")
    print("-" * 50)
    print(f"Total spent: {total:.2f}\n")


def view_by_category():
    if not os.path.exists(FILENAME):
        print("No expenses recorded yet.\n")
        return

    totals = {}
    with open(FILENAME, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cat = row["category"]
            totals[cat] = totals.get(cat, 0.0) + float(row["amount"])

    if not totals:
        print("No expenses recorded yet.\n")
        return

    print("\nSpending by category:")
    for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {cat:<15}{amt:.2f}")
    print()


def main():
    init_file()
    menu = """
=== Expense Tracker ===
1. Add expense
2. View all expenses
3. View totals by category
4. Exit
Choose an option (1-4): """

    while True:
        choice = input(menu).strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_by_category()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()
