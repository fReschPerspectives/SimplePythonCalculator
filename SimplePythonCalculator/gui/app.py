import platform
import tkinter
from decimal import Decimal

from SimplePythonCalculator.core.calculator import Calculator

# Global variables for GUI components (will be initialized lazily)
result = None
main_window = None
button_frame = None
result_frame = None

# Calculator instance
CALC = Calculator()


def initialize_gui():
    """Initialize the GUI components only when needed."""
    global result, main_window, button_frame, result_frame
    
    # Only initialize if not already done
    if result is not None:
        return
    
    main_window = tkinter.Tk()
    main_window.title("Calculator")
    if platform.system() == "Windows":
        main_window.geometry("100x100")
        result_frame = tkinter.Frame(main_window, padx=9)
        result_frame.grid(row=0, column=0, sticky="new")
        result = tkinter.Entry(result_frame, width=17)
        result.insert(0, "0.0")
        result.grid(row=0, column=0, sticky="new")

        button_frame = tkinter.Frame(main_window, padx=5)
        button_frame.grid(row=1, column=0, sticky="new")
    elif platform.system() == "Linux":
        main_window.geometry("225x180")
        result_frame = tkinter.Frame(main_window, padx=9)
        result_frame.grid(row=0, column=0, sticky="new")
        result = tkinter.Entry(result_frame, width=22)
        result.insert(0, "0.0")
        result.grid(row=0, column=0, sticky="new")

        button_frame = tkinter.Frame(main_window, padx=5)
        button_frame.grid(row=1, column=0, sticky="new")
    else:
        main_window.geometry("225x175")
        result_frame = tkinter.Frame(main_window, padx=9)
        result_frame.grid(row=0, column=0, sticky="new")
        result = tkinter.Entry(result_frame, width=22)
        result.insert(0, "0.0")
        result.grid(row=0, column=0, sticky="new")

        button_frame = tkinter.Frame(main_window, padx=5)
        button_frame.grid(row=1, column=0, sticky="new")

    # Button layout: (text, command, row, col, colspan)
    buttons = [
        ("C", clear, 1, 0),
        ("CE", clear_all, 1, 2),
        ("%", percent_function, 1, 4),
        ("/", lambda: perform_operation("divide"), 1, 6),
        ("7", lambda: entry_update("7"), 2, 0),
        ("8", lambda: entry_update("8"), 2, 2),
        ("9", lambda: entry_update("9"), 2, 4),
        ("+", lambda: perform_operation("add"), 2, 6),
        ("4", lambda: entry_update("4"), 3, 0),
        ("5", lambda: entry_update("5"), 3, 2),
        ("6", lambda: entry_update("6"), 3, 4),
        ("-", lambda: perform_operation("subtract"), 3, 6),
        ("1", lambda: entry_update("1"), 4, 0),
        ("2", lambda: entry_update("2"), 4, 2),
        ("3", lambda: entry_update("3"), 4, 4),
        ("*", lambda: perform_operation("multiply"), 4, 6),
        ("0", lambda: entry_update("0"), 5, 0),
        (".", lambda: entry_update("."), 5, 2),
        ("=", equals, 5, 4, 3, 8),
    ]

    for b in buttons:
        text, cmd, row, col = b[:4]
        colspan = b[4] if len(b) > 4 else 1
        width = b[5] if len(b) > 5 else 2
        create_button(button_frame, text, cmd, row, col, colspan, width)


def get_entry_value():
    """Get value from the result entry field."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    value = result.get()
    try:
        CALC.input_value = Decimal(value)
    except (ValueError, TypeError):
        pass


def entry_update(value):
    """Update the entry field with a new value."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    try:
        current = "" if result.get() == "0.0" else result.get()
        new_value = current + str(value)
        result.delete(0, tkinter.END)
        result.insert(0, new_value)
    except ValueError:
        pass


def clear():
    """Clear the result field."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    result.delete(0, tkinter.END)
    result.insert(0, "0.0")


def clear_all():
    """Clear all calculator state and result field."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    clear()
    CALC.init_state = True
    CALC.lock = False
    CALC.refresh_screen = False
    CALC.procedure = ""
    CALC.initial_value = Decimal('0.0')
    CALC.input_value = Decimal('0.0')
    CALC.current_value = Decimal('0.0')
    CALC.final_value = Decimal('0.0')


def percent_function():
    """Convert the current value to percentage."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    get_entry_value()
    CALC.current_value = (CALC.input_value / Decimal('100')).normalize()
    result.delete(0, tkinter.END)
    result.insert(0, str(CALC.current_value))


def equal_entries():
    """Process the equal operation."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    get_entry_value()
    if not CALC.lock:
        CALC.current_value = CALC.input_value
    if CALC.procedure == "add":
        CALC.add()
    elif CALC.procedure == "subtract":
        CALC.subtract()
    elif CALC.procedure == "multiply":
        CALC.multiply()
    elif CALC.procedure == "divide":
        CALC.divide()
    result.delete(0, tkinter.END)
    result.insert(0, str(CALC.current_value))
    CALC.set_final_value()
    CALC.lock = True


def perform_operation(method):
    """Perform an operation like add, subtract, etc."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    if CALC.init_state:
        get_entry_value()
        if not CALC.lock:
            CALC.current_value = Decimal(str(CALC.input_value))
        CALC.procedure = method
        CALC.init_state = False
        CALC.refresh_screen = True
        CALC.lock = True
        result.delete(0, tkinter.END)
    else:
        if not CALC.lock:
            CALC.current_value = Decimal(str(CALC.input_value))
        equal_entries()
        CALC.procedure = method
        CALC.lock = True
        CALC.refresh_screen = False
        result.delete(0, tkinter.END)


def equals():
    """Handle the equals button click."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    equal_entries()
    CALC.lock = False
    CALC.init_state = True
    CALC.refresh_screen = True
    CALC.current_value = Decimal('0.0')


def create_button(frame, text, command, row, col, colspan=1, width=2):
    """Create a button with the given properties."""
    # Initialize GUI if needed
    if result is None:
        initialize_gui()
    
    btn = tkinter.Button(frame, text=text, command=command, width=width)
    btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew")
    return btn


def main():
    """Main function to start the calculator application."""
    # Ensure GUI is initialized
    initialize_gui()
    
    # Ensure GUI is properly initialized before calling update and mainloop
    if main_window is not None:
        main_window.update()
        main_window.minsize(
            result_frame.winfo_width(),
            result_frame.winfo_height() + button_frame.winfo_height() + 5,
        )
        main_window.mainloop()