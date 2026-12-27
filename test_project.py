import pytest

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


@pytest.mark.parametrize("bad", ["nan", "inf", "-inf", "1e999", "0", "-5", "0.004", "0.0099", "abc", ""])
def test_add_expense_asks_again_for_invalid_amount(monkeypatch, bad):
    inputs = iter([bad, "12.5", "Food", "Lunch"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.add_expense()["amount"] == 12.5


def test_load_expenses_without_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert project.load_expenses() == []


@pytest.mark.parametrize(
    "content", [b"{broken", b"", b"\xff\xfe\x00", b'{"amount": 1}', b"[1]", b'[{"amount": 1}]']
)
def test_damaged_file_is_reported_and_kept(tmp_path, monkeypatch, content):
    monkeypatch.chdir(tmp_path)
    data_file = tmp_path / "expenses.json"
    data_file.write_bytes(content)
    # If the program starts anyway, add an expense so an overwrite would show.
    inputs = iter(["1", "5", "Food", "Lunch", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    with pytest.raises(SystemExit) as error:
        project.main()

    assert "expenses.json" in str(error.value)
    assert data_file.read_bytes() == content


def test_add_expense_accepts_one_cent(monkeypatch):
    inputs = iter(["0.01", "Food", "Candy"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.add_expense()["amount"] == 0.01
