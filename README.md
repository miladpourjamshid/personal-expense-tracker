# Personal Expense Tracker

> A Python command-line application for recording, reviewing, filtering, and analyzing personal expenses.

Personal Expense Tracker is a small but complete Python application built to practice core software-development concepts: modular functions, input validation, exception handling, JSON persistence, and unit testing.

## Features

- Add and validate expense records
- View saved expenses
- Filter expenses by category, case-insensitively
- Calculate total spending
- Persist data locally in JSON
- Handle missing or damaged data files safely
- Unit tests for core functionality

## Project structure

```text
personal-expense-tracker/
├── project.py       # Application logic and command-line interface
├── test_project.py  # Unit tests
├── DESIGN.md        # Design and implementation decisions
└── README.md        # Project documentation
```

## Technologies

- Python 3
- JSON
- File I/O
- Exception handling
- pytest

## Getting started

### Requirements

- Python 3

### Run the application

```bash
git clone https://github.com/miladpourjamshid/personal-expense-tracker.git
cd personal-expense-tracker
python3 project.py
```

Your expenses are saved in `expenses.json`, which is created on first use and ignored by Git.

### Run tests

```bash
python3 -m pytest
```

## Engineering concepts demonstrated

- Functions and modular design
- Lists and dictionaries
- Input validation
- Exception handling
- File persistence
- JSON serialization
- Case-insensitive filtering
- Unit testing
- Command-line application design

## Video demo

[Watch the project demo](https://youtu.be/XSVI1vOQj9M)

## Future improvements

- Add expense dates
- Edit and delete existing expenses
- Add budgets and spending limits
- Add monthly and category summaries
- Export data to CSV
- Add a graphical or web interface
- Migrate persistence to SQLite

## License

[MIT](LICENSE)

## Author

**Milad Pourjamshid**

GitHub: https://github.com/miladpourjamshid
