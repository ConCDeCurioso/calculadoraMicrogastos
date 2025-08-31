# logical_business/expense_converter.py

from typing import Literal

Period = Literal["daily", "weekly", "monthly"]

# Promedios robustos (evitan sesgos por meses de 28/31 días)
DAYS_PER_WEEK = 7.0
DAYS_PER_MONTH = 30.44
WEEKS_PER_MONTH = 4.345

def convert_amount(amount: float, from_frequency: Period, to_period: Period) -> float:
    """
    Converts an amount expressed in a given frequency into the target period.

    Example:
        - 50 (weekly) -> monthly  => 50 * 4.345
        - 300 (monthly) -> daily  => 300 / 30.44
    """
    if from_frequency == to_period:
        return float(amount)

    # Normalize to daily first
    if from_frequency == "daily":
        daily = amount
    elif from_frequency == "weekly":
        daily = amount / DAYS_PER_WEEK
    elif from_frequency == "monthly":
        daily = amount / DAYS_PER_MONTH
    else:
        # Fallback: treat unknown as monthly to avoid crashing
        daily = amount / DAYS_PER_MONTH

    # From daily to target period
    if to_period == "daily":
        return daily
    if to_period == "weekly":
        return daily * DAYS_PER_WEEK
    if to_period == "monthly":
        return daily * DAYS_PER_MONTH

    return float(amount)
