"""
=== Budget Methods ===
1. Budget(float, list, list, list, list)
2. add_transaction(float, str, str, str): void
3. get_total_spent(): float
4. get_transaction_choices(): list of tuples
5. get_remaining_budget(): float
6. add_category(str, float): void
7. get_category_by_name(str): Category
8. add_debt(str, float, float): void
9. get_debt_choices(): list of tuples
10. add_sinking_fund(str, float, float): void
11. get_fund_choices(): list of tuples
12. get_transaction_by_index
13. delete_transaction_by_index
14. get_debt_by_index
15. delete_debt_by_index
16. get_sinking_fund_by_index
17. delete_sinking_fund_by_index
18. get_summary_by_category
19. get_category_summary
20. to_dict
21. save_to_file
22. from_dict
23. load_from_file
"""

import json

# Importing the other classes
from category import Category
from debt import Debt
from sinking_fund import Sinking_Fund
from transaction import Transaction

class Budget:
    def __init__(self, monthly_income = 0, categories = [], transactions = [], sinking_funds = [], debts = []):
        self.__monthly_income = monthly_income
        self.__categories = []
        self.__transactions = []
        self.__sinking_funds = []
        self.__debts = []

    def add_transaction(self, amount, category_name, description, date):
        transaction = Transaction(amount, category_name, description, date)
        self.__transactions.append(transaction)

    def get_total_spent(self):
        total = 0

        # Looping through our transaction list and adding up their amounts
        for transaction in self.__transactions:
            total += transaction.get_amount()
        return total

    def get_transaction_choices(self):
        choice_list = []
        transaction_number = 1

        # Looping through our transaction list
        for transaction in self.__transactions:
            formatted_string = f"{transaction.get_date()} - {transaction.get_description()} (${transaction.get_amount():.2f}) in {transaction.get_category()}" # Formatting each attribute of the transaction
            choice_tuple = (transaction_number, formatted_string)
            choice_list.append(choice_tuple)

            transaction_number += 1

        return choice_list

    def get_remaining_budget(self):
        amount_spent = 0 

        # Looping through the transactions and finding the amount spent
        for transaction in self.__transactions:
            amount_spent += transaction.get_amount()
        return self.__monthly_income - amount_spent

    def add_category(self, name: str, budget_limit: float):
        self.__categories.append(Category(name, budget_limit)) # Adding a category with the provided attributes

    def get_category_by_name(self, name: str):
        for category in self.__categories: # Looping through the category list
            if category.get_name() == name:
                return category

    def add_debt(self, name: str, amount: float, amount_paid: float):
        self.__debts.append(Debt(name, amount, amount_paid)) # Adding a debt with the provided attributes

    def get_debt_choices (self):
        formatted_debt_list = []
        debt_number = 1

        # Looping through the debts
        for debt in self.__debts:
            formatted_string = f"name: {debt.get_name()}, Paid ${debt.get_amount_paid():.2f} / ${debt.get_total_amount():.2f}" # Formatting how we display our debt attributes
            debt_tuple = (debt_number, formatted_string)
            formatted_debt_list.append(debt_tuple)

            debt_number += 1

        return formatted_debt_list

    def add_sinking_fund(self, name: str, goal_amount: float, current_amount: float):
        self.__sinking_funds.append(Sinking_Fund(name, goal_amount, current_amount)) # Adding a sinking fund with the provided attributes
 
    def get_fund_choices(self):
        sinking_funds = []
        fund_number = 1

        # Looping over our sinking fund list
        for funds in self.__sinking_funds:
            formatted_string = f"{funds.get_name()} Saved ${funds.get_current_amount():.2f} / ${funds.get_goal_amount():.2f}" # Formatting how we print the sinking fund object
            fund_tuple = (fund_number, formatted_string)
            sinking_funds.append(fund_tuple)

            fund_number += 1

        return sinking_funds

    def get_monthly_income(self):
        return self.__monthly_income

    def get_categories(self):
        return self.__categories

    def get_transactions(self):
        return self.__transactions

    def get_sinking_funds(self):
        return self.__sinking_funds

    def get_debts(self):
        return self.__debts

    def set_monthly_income(self, monthly_income):
        self.__monthly_income = monthly_income

    def set_categories(self, categories):
        self.__categories = categories

    def set_transactions(self, transactions):
        self.__transactions = transactions

    def set_sinking_funds(self, sinking_funds):
        self.__sinking_funds = sinking_funds

    def set_debts(self, debts):
        self.__debts = debts

    # This will be a helper function for deleting and editing a transaction
    def get_transaction_by_index(self, index):
        return self.__transactions[index - 1]

    def delete_transaction_by_index(self, index):
        self.__transactions.pop(index - 1)

    # This will be a helper function for deleting and editing a debt
    def get_debt_by_index(self, index):
        return self.__debts[index - 1]

    def delete_debt_by_index(self, index):
        self.__debts.pop(index - 1)

    # This will be a helper function for deleting and editing a sinking fund
    def get_sinking_fund_by_index(self, index):
        return self.__sinking_funds[index - 1]

    def delete_sinking_fund_by_index(self, index):
        self.__sinking_funds.pop(index - 1)

    # This will be a helper function for deleting and editing a category
    def get_summary_by_category(self):
        amount_spent_by_category = {}

        all_transactions = self.get_transactions()

        for category in self.__categories:
            spent = category.get_spent_amount(all_transactions)

            amount_spent_by_category[category.get_name()] = spent

        return amount_spent_by_category

    def get_category_summary(self, category_name):
        category = self.get_category_by_name(category_name)

        if not category:
            return None

        total_spent = 0
        transaction_details = []

        for transaction in self.__transactions:
            if transaction.get_category() == category_name:
                total_spent += transaction.get_amount()

                details = {"amount": transaction.get_amount(), "description": transaction.get_description(), "date": transaction.get_date()}
                transaction_details.append(details)

        spending_info = {"category": category_name, "total": total_spent, "limit": category.get_budget_limit(), "transactions": transaction_details} # Final dictionary with all spending info
        return spending_info

    def to_dict(self):
        return {
            "monthly_income": self.get_monthly_income(),
            "categories": [category.to_dict() for category in self.__categories],
            "transactions": [transaction.to_dict() for transaction in self.__transactions],
            "sinking_funds": [sinking_fund.to_dict() for sinking_fund in self.__sinking_funds],
            "debts": [debt.to_dict() for debt in self.__debts]
        }

    def save_to_file(self, file_name):
        data = self.to_dict() # Getting the dictionary representation of the budget
        with open(file_name, "w") as file:
            json.dump(data, file)

    @staticmethod
    def from_dict(budget_dictionary):
        new_budget = Budget() # Creating a new empty budget

        new_budget.set_monthly_income(budget_dictionary.get("monthly_income", 0))

        if "categories" in budget_dictionary:
            for category_data in budget_dictionary["categories"]:
                new_budget.add_category(category_data["name"], category_data["budget_limit"])

        if "transactions" in budget_dictionary:
            for transaction_data in budget_dictionary["transactions"]:
                transaction_object = Transaction.from_dict(transaction_data)
                new_budget.__transactions.append(transaction_object)

        if "sinking_funds" in budget_dictionary:
            for sinking_fund_data in budget_dictionary["sinking_funds"]:
                sinking_fund_object = Sinking_Fund.from_dict(sinking_fund_data)
                new_budget.__sinking_funds.append(sinking_fund_object)

        if "debts" in budget_dictionary:
            for debt_data in budget_dictionary["debts"]:
                debt_object = Debt.from_dict(debt_data)
                new_budget.__debts.append(debt_object)

        return new_budget
    
    @staticmethod
    def load_from_file(file_name):
        try:
            with open(file_name, "r") as file:
                data = json.load(file)
                return Budget.from_dict(data)
        except FileNotFoundError:
            # Returning an empty budget if the file doesn't exist
            return Budget()

    @staticmethod
    def rollover(previous_budget):
        new_budget = Budget() # Creating a new empty budget
        new_budget.set_monthly_income(previous_budget.get_monthly_income()) # Setting the monthly income to the previous budget's income

        # Looping through the previous budget's categories and adding them to the new budget
        for category in previous_budget.get_categories():
            new_budget.add_category(category.get_name(), category.get_budget_limit())

        # Looping through the previous budget's debts and adding them to the new budget
        for debt in previous_budget.get_debts():
            new_budget.add_debt(debt.get_name(), debt.get_total_amount(), debt.get_amount_paid())

        # Looping through the previous budget's sinking funds and adding them to the new budget'
        for fund in previous_budget.get_sinking_funds():
            new_budget.add_sinking_fund(fund.get_name(), fund.get_goal_amount(), fund.get_current_amount())

        return new_budget