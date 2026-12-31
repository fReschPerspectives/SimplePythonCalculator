# Simple Python Calculator

This is a simple calculator application built with Python and tkinter.

## Project Structure

```
SimplePythonCalculator/
├── core/
│   ├── __init__.py
│   └── calculator.py     # Core calculator logic
├── gui/
│   ├── __init__.py
│   └── app.py            # GUI application
├── main.py               # Main entry point
└── tests/
    ├── test_core_calculator.py
    └── test_calculator_gui.py
```

## Core/GUI Separation

The calculator is separated into two main components:

- **Core**: `SimplePythonCalculator/core/calculator.py` - Contains all the calculation logic and business rules
- **GUI**: `SimplePythonCalculator/gui/app.py` - Contains all the graphical user interface elements and interactions

This separation allows for easier testing and maintenance of each component independently.

## Technical Stack

- **Python 3.x** - Primary programming language
- **Tkinter** - GUI library for building the user interface
- **pytest** - Testing framework

## Functionality

The calculator supports basic arithmetic operations:
- Addition (+)
- Subtraction (-)
- Multiplication (* )
- Division (/)
- Clear (C)
- Clear All (CE)
- Percentage (%)
- Equals (=)

## Basic Usage

To run the calculator application:
```bash
python main.py
```

To run the tests:
```bash
pytest tests/
```

## Running Tests

The test suite is organized into two parts:
- `tests/test_core_calculator.py` - Tests for core calculator logic
- `tests/test_calculator_gui.py` - Tests for GUI interaction and functionality