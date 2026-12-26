#!/usr/bin/env python3
"""
Simple test to verify calculator functions work correctly
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Test the calculator functions directly
import CalculatorFunctions as cf

def test_calculator_logic():
    calc = cf.Calculator()
    
    # Test addition
    calc.current_value = 10
    calc.input_value = 5
    calc.procedure = 'add'
    calc.add()
    print(f"Addition: 10 + 5 = {calc.current_value}")
    assert calc.current_value == 15
    
    # Test subtraction
    calc.current_value = 10
    calc.input_value = 5
    calc.procedure = 'subtract'
    calc.subtract()
    print(f"Subtraction: 10 - 5 = {calc.current_value}")
    assert calc.current_value == 5
    
    # Test multiplication
    calc.current_value = 10
    calc.input_value = 5
    calc.procedure = 'multiply'
    calc.multiply()
    print(f"Multiplication: 10 * 5 = {calc.current_value}")
    assert calc.current_value == 50
    
    # Test division
    calc.current_value = 10
    calc.input_value = 5
    calc.procedure = 'divide'
    calc.divide()
    print(f"Division: 10 / 5 = {calc.current_value}")
    assert calc.current_value == 2.0
    
    print("All calculator logic tests passed!")

if __name__ == "__main__":
    test_calculator_logic()