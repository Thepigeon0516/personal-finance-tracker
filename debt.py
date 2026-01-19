"""
=== Debt Methods ===
1. Constructor(str, float)
2. make_payment
3. get_remaining_balance
4. to_dict
5. from_dict
getters and setters
"""

class Debt:
    def __init__(self, name: str, total_amount: float, amount_paid: float):
        self.__name = name
        self.__total_amount = total_amount
        self.__amount_paid = amount_paid

    def get_name(self):
        return self.__name

    def get_total_amount(self):
        return self.__total_amount

    def get_amount_paid(self):
        return self.__amount_paid

    def set_name(self, name):
        self.__name = name

    def set_total_amount(self, total_amount):
        self.__total_amount = total_amount

    def set_amount_paid(self, amount_paid):
        self.__amount_paid = amount_paid

    def make_payment(self, payment_amount):
        self.__amount_paid += payment_amount

    def get_remaining_balance(self):
        return self.__total_amount - self.__amount_paid
    
    # This will be a helper function for memory persistence (file usage to store data)
    def to_dict(self):
        return {
        "name": self.get_name(),
        "total_amount": self.get_total_amount(),
        "amount_paid": self.get_amount_paid()
        }

    # This will be a helper function for memory persistence (file usage to store data)
    @staticmethod
    def from_dict(debt_dictionary):
        return Debt(debt_dictionary["name"], debt_dictionary["total_amount"], debt_dictionary["amount_paid"])