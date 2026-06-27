# Smart Expense Tracker

A beautiful, clean, and interactive personal Expense Tracker application written in Python. It leverages **Streamlit** for the frontend UI, **Plotly** for elegant and interactive charts, and **Pandas** for efficient data transformations and analytics.

## Features

- **Live Tracking & Budgeting**: Monitor your monthly spending against a dynamic threshold with visual feedback meters.
- **Add & Organize Expenses**: Categorize your spendings easily with pre-configured filters and timestamps.
- **Interactive Analytics**: Hover, inspect, and analyze visual data representations like daily spending trends and spending share donut charts.
- **Search & Filter**: Find specific transactions instantaneously with text matching.
- **Persistent Storage**: All actions are auto-saved locally into a lightweight `expenses.csv` standard file.

## Getting Started

### Prerequisites
Make sure Python 3.8+ is installed.

### Installation

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Run the following command in your terminal to start the Streamlit web app server:
```bash
streamlit run main.py
```

### Running Tests
To ensure logic functionality behaves exactly as expected, run pytest:
```bash
pytest tests/
```
