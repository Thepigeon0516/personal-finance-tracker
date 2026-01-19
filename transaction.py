"""
=== Transaction Methods ===
1. Constructor(float, str, str, str)
2. get_spent_amount
3. to_dict
4. from_dict
getters and setters
"""

class Transaction:
    def __init__(self, amount: float, category_name: str, description: str, date: str):
        self.__amount = amount
        self.__category_name = category_name
        self.__description = description
        self.__date = date

    def get_amount(self):
        return self.__amount

    def get_category(self):
        return self.__category_name

    def get_description(self):
        return self.__description

    def get_date(self):
        return self.__date

    def set_amount(self, amount):
        self.__amount = amount

    def set_category(self, category_name):
        self.__category_name = category_name

    def set_description(self, description):
        self.__description = description

    def set_date(self, date):
        self.__date = date

    # This will be a helper function for memory persistence (file usage to store data)
    def to_dict(self):
        return {
        "amount": self.get_amount(),
        "category": self.get_category(),
        "description": self.get_description(),
        "date": self.get_date()
        }

    # This will be a helper function for memory persistence (file usage to store data)
    @staticmethod
    def from_dict(transaction_dict):
        return Transaction(transaction_dict["amount"], transaction_dict["category"], transaction_dict["description"], transaction_dict["date"])