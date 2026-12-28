# Simple Python Calculator

This is a simple calculator application built with Python and tkinter.

## Project Structure

```
SimplePythonCalculator/
├── Calculator.py          # Main GUI calculator application
├── CalculatorFunctions.py  # Core calculator logic
└── test_calculator.py     # Original test file (now moved)
```

## Tests

Tests have been organized into two separate files:
- `tests/test_core_calculator.py` - Tests for core calculator logic
- `tests/test_calculator_gui.py` - Tests for GUI interaction and functionality

## Files Moved

The following files were moved from the source directory to `tests/debug_files/`:
- `debug_logic.py`
- `verify_calc.py`

## Functionality

The calculator supports basic arithmetic operations:
- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)
- Clear (C)
- Clear All (CE)
- Percentage (%)
- Equals (=)

## Running the Application

To run the calculator:
```bash
python SimplePythonCalculator/Calculator.py
```

To run the tests:
```bash
pytest tests/
```