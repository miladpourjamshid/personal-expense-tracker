# Design Document

## Overview

Personal Expense Tracker is a command-line application written in Python that allows users to record, view, filter, and calculate their personal expenses.

The application is designed to be simple and easy to use. It does not require a database or a graphical user interface. Instead, it uses a JSON file to store expense information so that the user's data remains available when the program is run again.

## Data Storage

Expenses are stored in a file named expenses.json.

Each expense is represented as a dictionary containing three pieces of information: amount, category, and description.

The complete collection of expenses is stored as a list of dictionaries.

The program loads the saved expenses when it starts and saves the updated list whenever a new expense is added.

## Functions

### save_expenses(expenses)

This function receives the current list of expenses and saves it to expenses.json using Python's built-in json module.

The function uses JSON formatting with indentation so that the stored data is easy to read.

### load_expenses()

This function loads previously saved expenses from expenses.json.

If the file does not exist, the function returns an empty list. This allows the program to start normally when there are no saved expenses yet.

### add_expense()

This function asks the user to enter an amount, a category, and a description.

The function validates the amount and makes sure that it is greater than zero.

It also checks that the category and description are not empty.

After valid information is entered, the function creates and returns a dictionary representing the new expense.

### calculate_total(expenses)

This function receives the list of expenses and calculates the total amount of all stored expenses.

It loops through every expense and adds its amount value to a running total.

The final total is returned to the main program.

### filter_by_category(expenses, category)

This function receives the list of expenses and a category entered by the user.

It compares the category of each expense with the requested category and returns a new list containing only matching expenses.

The comparison is case-insensitive so that categories such as Food and food are treated as the same category.

## Main Program

The main() function controls the overall application.

When the program starts, it loads the saved expenses from expenses.json.

It then displays a menu with five options:

1. Add Expense
2. View Expenses
3. Filter by Category
4. Show Total
5. Exit

The user's choice determines which operation the program performs.

When the user adds an expense, the new expense is appended to the list and the updated list is saved to the JSON file.

When the user chooses to view expenses, the program displays all stored expenses.

When the user chooses to filter by category, the program asks for a category and displays matching expenses.

When the user chooses to show the total, the program calculates and displays the total amount of all stored expenses.

The program continues displaying the menu until the user selects the Exit option.

## Input Validation

Input validation is included to prevent invalid or incomplete data from being stored.

The program checks that:

- The amount is a valid, finite number.
- The amount is greater than zero.
- The category is not empty.
- The description is not empty.

If an invalid amount is entered, the program catches the ValueError exception and asks the user to enter a valid number.

If the amount is zero or negative, the program displays an error message and asks for another amount.

If the category or description is empty, the program asks the user to enter the information again.

## Error Handling

The program uses exception handling when converting the user's amount from text to a floating-point number.

A try and except ValueError block prevents the program from crashing if the user enters something that cannot be converted to a number.

The load_expenses() function also handles FileNotFoundError. If expenses.json does not exist, the program returns an empty list instead of stopping with an error.

If expenses.json is damaged, the program explains the problem and exits without changing the file, so the data can be repaired.

## Testing

The project includes a separate file named test_project.py for unit testing.

The tests verify important functions independently from the main menu.

The tests include checking that:

- Expenses can be saved and loaded correctly.
- The total amount is calculated correctly.
- Expenses can be filtered by category.
- Expense data can be created correctly.

The tests help confirm that the main functionality of the application works as expected.

## Design Decisions

JSON was selected for data storage because it is simple, human-readable, and included in Python's standard library through the json module.

The program is divided into multiple functions instead of placing all the code inside main(). This makes the program easier to understand, maintain, and test.

Dictionaries are used to represent individual expenses because each expense contains related fields such as amount, category, and description.

A list is used to store multiple expenses because expenses need to be added, accessed, and processed as a collection.

The application uses a command-line interface because the main goal of the project is to demonstrate Python programming concepts while keeping the application simple.

## Future Improvements

Possible future improvements could include:

- Adding dates to expenses.
- Allowing users to edit or delete existing expenses.
- Adding monthly or weekly expense summaries.
- Adding more advanced filtering options.
- Exporting expenses to CSV format.
- Adding a graphical user interface.
- Adding charts to visualize spending by category.
- Supporting budgets and spending limits.

## Conclusion

The Personal Expense Tracker demonstrates how Python can be used to build a practical command-line application.

The project combines functions, loops, conditionals, exception handling, user input validation, lists, dictionaries, file input and output, JSON data storage, and unit testing.

The modular design makes each part of the application responsible for a specific task and allows the functions to be tested independently.