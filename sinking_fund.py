"""
=== Sinking Fund Methods ===
1. Constructor(str, float, float)
2. add_contribution
3. get_progress
4. get_percent_saved
5. to_dict
6. from_dict
getters and setters
"""

class Sinking_Fund:
    def __init__(self, name: str, goal_amount: float, current_amount: float):
        self.__name = name
        self.__goal_amount = goal_amount
        self.__current_amount = current_amount

    def get_name(self):
        return self.__name

    def get_goal_amount(self):
        return self.__goal_amount

    def get_current_amount(self):
        return self.__current_amount

    def set_name(self, name):
        self.__name = name

    def set_goal_amount(self, amount):
        self.__goal_amount = amount

    def set_current_amount(self, amount):
        self.__current_amount = amount

    def add_contribution(self, amount):
        self.__current_amount += amount

    def get_progress(self):
        if self.__goal_amount == 0:
            return 0
        return self.__current_amount / self.__goal_amount * 100

    def get_percent_saved(self):
        return self.get_progress()
    
    def to_dict(self):
        return {
        "name": self.get_name(),
        "total_amount": self.get_goal_amount(),
        "current_amount": self.get_current_amount()
        }

    @staticmethod
    def from_dict(sinking_fund_dict):
        return Sinking_Fund(sinking_fund_dict["name"], sinking_fund_dict["total_amount"], sinking_fund_dict["current_amount"])