from typing import Union


class Calculator:
    @staticmethod
    def multiply(a: Union[int, float, str], b: Union[int, float, str]) -> float:
        """
        Multiply two numbers.

        Args:
            a: The first number (or numeric string).
            b: The second number (or numeric string).

        Returns:
            float: The product of a and b.
        """
        return float(a) * float(b)

    @staticmethod
    def calculate_total(*x: float) -> float:
        """
        Calculate sum of the given list of numbers.

        Args:
            x: Floating point numbers.

        Returns:
            float: The sum of numbers in x.
        """
        return sum(float(v) for v in x)

    @staticmethod
    def calculate_daily_budget(total: float, days: int) -> float:
        """
        Calculate daily budget.

        Args:
            total (float): Total cost.
            days (int): Total number of days.

        Returns:
            float: Expense for a single day.
        """
        return float(total) / float(days) if days > 0 else 0.0
