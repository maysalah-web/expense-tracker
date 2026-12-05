# Expense Tracker

A simple command-line program written in Python to record and review personal spending.

## Features
- Add expenses with a description, category, and amount
- View all expenses in a table
- See total spending and totals by category
- Filter expenses by category
- Delete an expense
- Data is saved to `expenses.json`, so it is kept between runs

## Built With
- Python 3 (standard library only: `json`, `os`, `datetime`)

## How to Run
1. Install Python 3
2. Download `expense_tracker.py`
3. In a terminal, run:
   ```
   python expense_tracker.py
   ```

## What I Learned
- Reading and writing JSON files
- Using functions to organize a program
- Handling bad user input with `try/except`
- Using lists and dictionaries to group data

## Next Steps
- Store the data in a SQLite database instead of a JSON file
- Build a simple web version
