import json


def save_expenses(expenses):
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []               

def add_expense():
    while True:
        try:
            amount = float(input("Amount: $"))

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")
            continue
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

    print("Epense added succesfully!")

    return expense

def calculate_total(expenses):
    total= 0

    for expense in expenses:
        total += expense["amount"]

    return total        


def filter_by_category(expenses, category):   
    filtered = []

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            filtered.append(expense)

    return filtered

def main():
    print("=" * 40)
    print("       PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("Welcome!")

    expenses = load_expenses()
    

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
        choice = input("Choose an option: ")

        if choice == "1":
            expense = add_expense()
            expenses.append(expense)
            save_expenses(expenses)

        elif choice == "2":
            print("\nEXPENSES")
            print("-------------------------")

            if not expenses:
                print("No expenses found.")
            else:
                for expense in expenses:
                    print(
                        f"${expense['amount']:.2f} | "
                        f"{expense['category']} | "
                        f"{expense['description']}"
                    )

    

                print("------------------------------")


        elif choice == "3":
            category = input("Enter a category to filter: ").strip()

            filtered = filter_by_category(expenses, category)

            print("\nFILTERED EXPENSES")
            print("--------------------------")

            if not filtered:
                print("No expenses found for this category.")
            else:
                for expense in filtered:
                    print(
                        f"${expense['amount']:.2f} | "
                        f"{expense['category']} | "
                        f"{expense['description']}"
                    )

            print("--------------------------")

        elif choice == "4":
            total = calculate_total(expenses)

            print("\nTOTAL EXPENSES")
            print("-------------------------")
            print(f"Total: ${total:.2f}")
            print("-------------------------")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-5.")

if __name__ == "__main__":
    main()


