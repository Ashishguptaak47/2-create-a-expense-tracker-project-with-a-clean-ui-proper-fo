import os
import pytest
import pandas as pd
import tempfile
from tracker import ExpenseTracker

@pytest.fixture
def temp_tracker():
    # Use a temporary file for tests
    fd, path = tempfile.mkstemp(suffix=".csv")
    os.close(fd)
    tracker = ExpenseTracker(data_file=path)
    yield tracker
    if os.path.exists(path):
        os.remove(path)

def test_empty_tracker_initialization(temp_tracker):
    df = temp_tracker.df
    assert len(df) == 0
    assert list(df.columns) == ["Date", "Category", "Amount", "Description"]

def test_add_expense(temp_tracker):
    date = "2023-10-01"
    category = "Food"
    amount = 15.50
    description = "Lunch bill"
    
    temp_tracker.add_expense(date, category, amount, description)
    
    # Reload and test state
    df = temp_tracker.load_data()
    assert len(df) == 1
    assert df.iloc[0]["Amount"] == 15.50
    assert df.iloc[0]["Category"] == "Food"
    assert df.iloc[0]["Description"] == "Lunch bill"

def test_invalid_amount_adds_fails(temp_tracker):
    with pytest.raises(ValueError):
        temp_tracker.add_expense("2023-10-01", "Food", "not-a-number", "Lunch")

def test_get_summary(temp_tracker):
    temp_tracker.add_expense("2023-10-01", "Food", 20.00, "Tacos")
    temp_tracker.add_expense("2023-10-02", "Rent & Utilities", 100.00, "Power bill")
    
    summary = temp_tracker.get_summary()
    assert summary["total"] == 120.00
    assert summary["categories"]["Food"] == 20.00
    assert summary["categories"]["Rent & Utilities"] == 100.0

def test_clear_all(temp_tracker):
    temp_tracker.add_expense("2023-10-01", "Food", 20.00, "Tacos")
    assert len(temp_tracker.df) == 1
    
    temp_tracker.clear_all()
    assert len(temp_tracker.df) == 0
