import unittest
from unittest.mock import patch, MagicMock
import sys
import os

# Add the current directory to the path to import Calculator
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestCalculator(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        pass

    def tearDown(self):
        """Clean up after each test method."""
        pass

    def test_calculator_functions_work(self):
        """Test that calculator logic still works properly."""
        # Import the CalculatorFunctions module directly
        from SimplePythonCalculator import CalculatorFunctions as cf
        
        calc = cf.Calculator()
        calc.current_value = 10
        calc.input_value = 5
        calc.procedure = 'add'
        calc.add()
        self.assertEqual(calc.current_value, 15)
        
        # Test other operations
        calc.current_value = 10
        calc.input_value = 5
        calc.procedure = 'subtract'
        calc.subtract()
        self.assertEqual(calc.current_value, 5)
        
        calc.current_value = 10
        calc.input_value = 5
        calc.procedure = 'multiply'
        calc.multiply()
        self.assertEqual(calc.current_value, 50)
        
        calc.current_value = 10
        calc.input_value = 5
        calc.procedure = 'divide'
        calc.divide()
        self.assertEqual(calc.current_value, 2.0)

    def test_main_function_exists(self):
        """Test that main function exists and can be imported without hanging."""
        # Just test that the main function can be imported without hanging
        from Calculator import main
        self.assertIsNotNone(main)
        # We won't call main() because it would create GUI and hang tests

if __name__ == '__main__':
    unittest.main()