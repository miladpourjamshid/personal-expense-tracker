import json
import math


def save_expenses(expenses):
    """Save expenses to the local JSON data file."""
    with open("expenses.json", "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def load_expenses():
    """Load expenses from disk, returning an empty list when no file exists.

    Raises ValueError when the file is damaged.
    """
    try:
        with open("expenses.json", "r", encoding="utf-8") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        return []

    fields = {"amount", "category", "description"}
    if not isinstance(expenses, list) or not all(
        isinstance(expense, dict) and fields <= expense.keys() for expense in expenses
    ):
        raise ValueError("unexpected data format")
    return expenses


def add_expense():
    """Collect, validate, and return a new expense record."""
    while True:
        try:
            amount = float(input("Amount: $"))
            if not math.isfinite(amount):
                print("Please enter a valid number.")
                continue
            if amount < 0.01:
                print("Amount must be at least $0.01.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    category = input("Category: ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    description = input("Description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Description: ").strip()

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
    }

    print("Expense added successfully!")
    return expense


def calculate_total(expenses):
    """Return the total amount across all expenses."""
    return sum(expense["amount"] for expense in expenses)


def filter_by_category(expenses, category):
    """Return expenses matching a category without case sensitivity."""
    return [
        expense
        for expense in expenses
        if expense["category"].lower() == category.lower()
    ]


def display_expenses(expenses, title="EXPENSES"):
    """Display expense records in a readable table-like format."""
    print(f"\n{title}")
    print("-" * 28)

    if not expenses:
        print("No expenses found.")
        return

    for expense in expenses:
        print(
            f"${expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['description']}"
        )

    print("-" * 28)


def main():
    print("=" * 40)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("Welcome!")

    try:
        expenses = load_expenses()
    except ValueError as error:
        raise SystemExit(
            f"Cannot read expenses.json: {error}\n"
            "The file was not changed. Repair it, or move it away to start fresh."
        ) from error

    while True:
        print("\n" + "=" * 40)
        print("MENU")
        print("-" * 40)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter by Category")
        print("4. Show Total")
        print("5. Exit")
        print("=" * 40)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            expense = add_expense()
            expenses.append(expense)
            save_expenses(expenses)

        elif choice == "2":
            display_expenses(expenses)

        elif choice == "3":
            category = input("Enter a category to filter: ").strip()
            filtered = filter_by_category(expenses, category)
            display_expenses(filtered, "FILTERED EXPENSES")

        elif choice == "4":
            total = calculate_total(expenses)
            print("\nTOTAL EXPENSES")
            print("-" * 28)
            print(f"Total: ${total:.2f}")
            print("-" * 28)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()
