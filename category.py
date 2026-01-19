"""
=== Category Methods ===
1. Constructor(str, float)
2. get_spent_amount
3. to_dict
4. from_dict
getters and setters
"""

class Category:
    def __init__(self, name: str, budget_limit: float):
        self.__name = name
        self.__budget_limit = budget_limit

    def get_name(self):
        return self.__name

    def get_budget_limit(self):
        return self.__budget_limit

    def set_name(self, name):
        self.__name = name

    def set_budget_limit(self, budget_limit):
        self.__budget_limit = budget_limit

    # This is a helper function for finding the category summaries
    def get_spent_amount(self, transactions):
        total_spent = 0.0
        this_category = self.get_name()

        for transaction in transactions:
            transaction_category = transaction.get_category()

            if transaction_category == this_category:
                total_spent += transaction.get_amount()

        return total_spent

    def to_dict(self):
        return {
        "name": self.get_name(),
        "budget_limit": self.get_budget_limit()
        }

    @staticmethod
    def from_dict(dictionary):
        return Category(dictionary["name"], dictionary["budget_limit"])