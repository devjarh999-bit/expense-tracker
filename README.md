# 💰 Expense Tracker

A command-line expense tracker built in Python. I made this to track my own monthly spending — it saves everything to a JSON file so data is never lost.

## Features

- Add expenses with description, amount, and category
- View all expenses in a clean table format
- Category-wise spending summary with a text bar chart
- Delete any expense by ID
- Data saved automatically in `expenses.json`
- Supports categories: Food, Transport, Shopping, Entertainment, Bills, Other

## How to Run

```bash
python expense_tracker.py
```

No external libraries required!

## Example Output

```
--- Spending by Category ---
Food            ₹850.00   █████████ 42.5%
Transport       ₹400.00   ████ 20.0%
Shopping        ₹750.00   ███████ 37.5%

Total spent: ₹2000.00
```

## What I Learned

- File handling with JSON in Python
- Working with dictionaries and lists
- String formatting and f-strings
- Building a simple menu-driven CLI app

## Tech Stack

- Python 3
- Built-in `json`, `os`, `datetime` modules

---
Built to practice Python file handling and data structures 📊
