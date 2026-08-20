import project


def test_calculate_total():
    expenses = [
        {"amount": 10.0, "category": "Food", "description": "Lunch"},
        {"amount": 25.0, "category": "Shopping", "description": "Shirt"},
        {"amount": 15.0, "category": "Food", "description": "Dinner"},
    ]

    assert project.calculate_total(expenses) == 50.0


def test_filter_by_category():
    expenses = [
        {"amount": 10.0, "category": "Food", "description": "Lunch"},
        {"amount": 25.0, "category": "Shopping", "description": "Shirt"},
        {"amount": 15.0, "category": "food", "description": "Dinner"},
    ]

    result = project.filter_by_category(expenses, "FOOD")

    assert len(result) == 2
    assert result[0]["description"] == "Lunch"
    assert result[1]["description"] == "Dinner"


def test_add_expense(monkeypatch):
    inputs = iter([
        "25.50",
        "Food",
        "Lunch"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = project.add_expense()

    assert result == {
        "amount": 25.50,
        "category": "Food",
        "description": "Lunch"
    }


def test_save_and_load_expenses(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    expenses = [
        {"amount": 20.0, "category": "Food", "description": "Lunch"},
        {"amount": 30.0, "category": "Bills", "description": "Internet"},
    ]

    project.save_expenses(expenses)

    loaded = project.load_expenses()

    assert loaded == expenses