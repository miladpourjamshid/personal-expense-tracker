# Personal Expense Tracker

#### Video Demo: <[URL HERE](https://youtu.be/XSVI1vOQj9M)>

#### Description:

Personal Expense Tracker is a command-line application written in Python that helps users record, organize, review, and analyze their personal expenses. The purpose of this project is to provide a simple and practical way for users to keep track of their spending without requiring a database, external services, or a complicated graphical user interface.

The application allows users to add new expenses by entering an amount, a category, and a description. For example, a user can enter an expense of $25 for the Food category with the description "Dinner." Each expense is stored as a dictionary containing these three pieces of information. This structure makes it easy for the program to access and display individual parts of an expense later.

One of the main goals of the project is to make sure that invalid information is not accidentally stored. When the user enters an expense amount, the program checks that the value is a valid number and that it is greater than zero. If the user enters text instead of a number, the program displays an error message and asks for the amount again. The program also checks that the category and description are not empty. If either field is empty, the user is asked to provide the information again.

The application uses a JSON file named `expenses.json` to store expense data. JSON was chosen because it is simple, readable, and supported by Python's built-in `json` module. Saving the expenses to a file means that the information remains available after the program is closed. When the application starts, it calls the `load_expenses` function to read previously saved data. If the JSON file does not exist, the program handles the `FileNotFoundError` and starts with an empty list instead of crashing.

The main source code is contained in `project.py`. The program is organized into several functions, with each function responsible for a specific part of the application. The `save_expenses` function writes the current list of expenses to `expenses.json`. The `load_expenses` function reads the saved expenses from the JSON file. The `add_expense` function collects information from the user, validates the input, and creates a new expense dictionary.

The project also includes a `calculate_total` function. This function loops through all stored expenses and adds their amounts together to calculate the user's total spending. The result is displayed with two decimal places so that it is easy to read as a monetary value.

Another important feature is filtering expenses by category. The `filter_by_category` function receives the list of expenses and a category entered by the user. It compares the categories without being sensitive to uppercase or lowercase letters. For example, entering `food` will also find expenses saved under `Food`. This makes the filtering feature more convenient for users.

The program provides a simple menu when it starts. The user can choose from five options: add an expense, view all expenses, filter expenses by category, show the total amount of expenses, or exit the application. The menu continues to appear until the user chooses the exit option. If the user enters an invalid menu option, the program displays an error message and allows the user to try again.

When viewing expenses, the application displays the amount, category, and description for each stored expense. The amount is formatted to two decimal places. If there are no saved expenses, the program informs the user that no expenses were found. The same approach is used when filtering by category. If no expense matches the selected category, the program displays an appropriate message instead of producing an error.

The project also includes `test_project.py`, which contains unit tests for important functions in the application. The tests help verify that the program behaves correctly and that changes to the code do not accidentally break existing functionality. The tests include functionality related to saving and loading expenses, calculating totals, and filtering expenses by category.

The project uses Python's built-in `json` module and does not require a database or additional third-party libraries for the main application. I chose this approach because the purpose of the project is to demonstrate fundamental Python programming concepts while still creating a useful application. Keeping the data in a JSON file also makes the stored information easy to inspect and understand.

I divided the application into multiple functions instead of placing all of the code inside the `main` function. This design makes the program easier to understand, maintain, and test. Each function has a clear responsibility, which also makes it possible to test individual parts of the program independently.

Overall, this project demonstrates several concepts learned throughout CS50P, including functions, loops, conditionals, lists, dictionaries, user input, exception handling, file input and output, JSON data storage, string processing, input validation, and unit testing. The project combines these concepts into a practical command-line application that can be used to record and review personal expenses.

#### Files:

- `project.py` - Contains the main application and all of the program's functions.
- `expenses.json` - Stores saved expense information in JSON format.
- `test_project.py` - Contains unit tests for the application's functions.
- `DESIGN.md` - Explains the technical design and implementation decisions of the project.
- `README.md` - Provides documentation and instructions for using the project.

#### How to Run:

Make sure Python 3 is installed on your computer.

Open the project folder in a terminal and run:

```bash
python3 project.py