# Personal Finance Tracker

A backend system for managing personal finances, built with Python.

## System Architecture
![System Design](UML%20Diagram.jpg)
*Figure 1: High-level architectural design that shows the relationships between different classes.*

## Features
* **Budget Management:** Tracks monthly income along with spending limits.
* **Transaction Tracking:** Uses composition to link transactions to specific budget categories.
* **Debt Payoff:** Classes to track the total debt vs. the amount paid.
* **Data Persistence:** Uses JSON serialization for saving and loading the previous state.

## Usage
This is a backend logic library. Example use:

```python
from budget import Budget

# Initialize
my_budget = Budget(monthly_income=5000)

# Add a category and transaction
my_budget.add_category("Groceries", 400.00)
my_budget.add_transaction(150.50, "Groceries", "Weekly Shop", "2025-10-12")

# Check status
print(my_budget.get_category_summary("Groceries"))
