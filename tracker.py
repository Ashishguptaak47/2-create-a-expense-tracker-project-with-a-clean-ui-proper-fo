import os
import pandas as pd

DEFAULT_DATA_FILE = "expenses.csv"
DEFAULT_CATEGORIES = ["Food", "Rent & Utilities", "Entertainment", "Transport", "Healthcare", "Shopping", "Other"]

class ExpenseTracker:
    def __init__(self, data_file=DEFAULT_DATA_FILE):
        self.data_file = data_file
        self.columns = ["Date", "Category", "Amount", "Description"]
        self.load_data()

    def load_data(self) -> pd.DataFrame:
        if not os.path.exists(self.data_file) or os.stat(self.data_file).st_size == 0:
            self.df = pd.DataFrame(columns=self.columns)
            self.save_data()
        else:
            try:
                self.df = pd.read_csv(self.data_file)
                self.df["Date"] = pd.to_datetime(self.df["Date"]).dt.date
                self.df["Amount"] = pd.to_numeric(self.df["Amount"], errors='coerce').fillna(0.0)
            except Exception:
                self.df = pd.DataFrame(columns=self.columns)
        return self.df

    def save_data(self):
        self.df.to_csv(self.data_file, index=False)

    def add_expense(self, date, category, amount, description):
        try:
            amount_val = float(amount)
        except ValueError:
            raise ValueError("Amount must be a valid number.")
        
        new_row = pd.DataFrame([{
            "Date": date,
            "Category": category,
            "Amount": round(amount_val, 2),
            "Description": str(description).strip()
        }])
        
        self.df = pd.concat([self.df, new_row], ignore_index=True)
        self.save_data()
        return True

    def clear_all(self):
        self.df = pd.DataFrame(columns=self.columns)
        self.save_data()

    def get_summary(self):
        total = self.df["Amount"].sum()
        category_totals = self.df.groupby("Category")["Amount"].sum().to_dict()
        return {
            "total": round(total, 2),
            "categories": category_totals
        }
