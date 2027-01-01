"""
These are the functions needed for the basic calculator
GUI: basic arithmetic operations and display the results
"""

import typing
from decimal import Decimal


class Calculator:
    def __init__(self):
        self.init_state = True
        self.lock = False
        self.refresh_screen = False
        self.procedure = ""
        self.initial_value = Decimal('0.0')
        self.input_value = Decimal('0.0')
        self.current_value = Decimal('0.0')
        self.final_value = Decimal('0.0')

    def clear(self):
        self.current_value = Decimal('0')
        return

    def add(self) -> None:
        current_value = self.current_value
        result = current_value + self.input_value
        self.current_value = result
        return

    def subtract(self) -> None:
        result = self.current_value - self.input_value
        self.current_value = result
        return

    def multiply(self) -> None:
        result = self.current_value * self.input_value
        self.current_value = result
        return

    def divide(self) -> None:
        if self.input_value == 0:
            raise ZeroDivisionError("Division by zero")
        result = self.current_value / self.input_value
        self.current_value = result.normalize()
        return

    def set_input_value(self, input_value: typing.Union[float, str, Decimal]) -> None:
        if isinstance(input_value, Decimal):
            self.input_value = input_value
        else:
            try:
                self.input_value = Decimal(str(input_value))
            except (ValueError, TypeError, ArithmeticError):
                pass
        return

    def set_final_value(self) -> None:
        self.final_value = self.current_value
        return

    def get_final_value(self) -> Decimal:
        return self.final_value

    def print_input_value(self) -> None:
        print(self.input_value)
        return