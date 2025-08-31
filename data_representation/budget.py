from data_representation.bill import Bill


class Budget:
    """
    Represents a collection of bills (expenses) for analysis.

    Attributes:
        bills (list[Bill]): A list of Bill objects.
    """

    def __init__(self):
        self.bills: list[Bill] = []

    def add_bill(self, bill: Bill) -> None:
        """
        Adds a new Bill object to the budget.
        """
        self.bills.append(bill)

    def remove_bill(self, bill_name: str) -> bool:
        """
        Removes a Bill from the budget by its name.
        Returns True if removed, False if not found.
        """
        for bill in self.bills:
            if bill.name.lower() == bill_name.lower():
                self.bills.remove(bill)
                return True
        return False

    def get_total_expenses(self) -> float:
        """
        Calculates the total amount of all bills.
        """
        return sum(bill.amount for bill in self.bills)

    def get_total_by_category(self, category: str) -> float:
        """
        Calculates the total amount for a specific category (e.g., 'essential', 'microexpense').
        """
        return sum(bill.amount for bill in self.bills if bill.category == category.lower())

    def get_summary(self) -> dict:
        """
        Returns a summary of the budget with totals.
        """
        return {
            "total_expenses": self.get_total_expenses(),
            "total_essentials": self.get_total_by_category("essential"),
            "total_microexpenses": self.get_total_by_category("microexpense"),
            "number_of_bills": len(self.bills)
        }

    def get_all_bills(self) -> list[dict]:
        """
        Returns all bills as a list of dictionaries.
        """
        return [bill.get_data() for bill in self.bills]
