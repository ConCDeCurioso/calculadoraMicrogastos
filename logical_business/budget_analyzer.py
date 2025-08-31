# logical_business/budget_analyzer.py

from typing import Literal, Dict, List
from data_representation.budget import Budget
from data_representation.bill import Bill
from logical_business.expense_converter import convert_amount

Period = Literal["daily", "weekly", "monthly"]

def normalize_bill_amount(bill: Bill, period: Period) -> float:
    """
    Returns the bill amount normalized to the given period (daily/weekly/monthly).
    """
    return convert_amount(bill.amount, bill.frequency, period)

def summarize_budget_by_period(budget: Budget, period: Period) -> Dict[str, float]:
    """
    Produces totals for the selected period:
      - total_expenses
      - total_essentials
      - total_microexpenses
      - total_unknown
      - number_of_bills
    """
    total = 0.0
    total_ess = 0.0
    total_micro = 0.0
    total_unknown = 0.0

    for bill in budget.bills:
        amt = normalize_bill_amount(bill, period)
        total += amt

        cat = (bill.category or "unknown").lower()
        if cat == "essential":
            total_ess += amt
        elif cat == "microexpense":
            total_micro += amt
        else:
            total_unknown += amt

    return {
        "total_expenses": round(total, 2),
        "total_essentials": round(total_ess, 2),
        "total_microexpenses": round(total_micro, 2),
        "total_unknown": round(total_unknown, 2),
        "number_of_bills": len(budget.bills)
    }

def category_breakdown(budget: Budget, period: Period) -> Dict[str, float]:
    """
    Returns a dict category -> total (normalized to the given period).
    """
    breakdown: Dict[str, float] = {}
    for bill in budget.bills:
        cat = (bill.category or "unknown").lower()
        breakdown.setdefault(cat, 0.0)
        breakdown[cat] += normalize_bill_amount(bill, period)

    # Round results
    return {k: round(v, 2) for k, v in breakdown.items()}

def list_normalized_bills(budget: Budget, period: Period) -> List[Dict]:
    """
    Returns each bill with its normalized amount to the given period.
    Useful for tables in the GUI.
    """
    data = []
    for bill in budget.bills:
        data.append({
            "name": bill.name,
            "category": bill.category,
            "frequency": bill.frequency,
            "normalized_amount": round(normalize_bill_amount(bill, period), 2),
            "date": bill.date.isoformat(),
            "description": bill.description
        })
    return data
