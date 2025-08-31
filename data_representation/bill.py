from datetime import date


class Bill:
    """
    Represents a financial bill or expense.

    Attributes:
        name (str): The name of the expense (e.g., Netflix, Pizza Hut).
        amount (float): The cost of the expense in local currency.
        frequency (str): How often the expense occurs ('daily', 'weekly', 'monthly').
        category (str): Type of expense ('essential', 'microexpense', 'unknown').
        date (date): The date when the expense occurred.
        description (str): Additional details about the expense.
    """

    def __init__(
        self,
        name: str,
        amount: float,
        frequency: str = "monthly",
        category: str = "unknown",
        expense_date: date = None,
        description: str = ""
    ):
        self.name = name
        self.amount = amount
        self.frequency = frequency.lower()
        self.category = category.lower()
        self.date = expense_date if expense_date else date.today()
        self.description = description

    def __str__(self) -> str:
        return f"{self.name} - {self.amount} Q ({self.frequency}, {self.category})"

    def get_data(self) -> dict:
        """
        Returns the data of the Bill object as a dictionary.
        Useful for exporting, debugging, or sending to other layers.
        """
        return {
            "name": self.name,
            "amount": self.amount,
            "frequency": self.frequency,
            "category": self.category,
            "date": self.date.isoformat(),
            "description": self.description
        }
