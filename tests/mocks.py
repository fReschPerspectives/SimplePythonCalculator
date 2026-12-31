"""
Mocking layer for Tkinter to enable headless execution of GUI tests.

This module provides mock implementations of Tkinter widgets and the mainloop
to allow testing of GUI code without requiring a physical display.
"""

import sys
from unittest.mock import MagicMock, patch
from contextlib import contextmanager


class MockTk:
    """Mock Tkinter.Tk window that simulates basic window behavior."""

    def __init__(self, *args, **kwargs):
        self._title = ""
        self._geometry = ""
        self._min_size = None
        self._destroyed = False

    def title(self, new_title=None):
        if new_title is None:
            return self._title
        self._title = new_title

    def geometry(self, new_geometry=None):
        if new_geometry is None:
            return self._geometry
        self._geometry = new_geometry

    def minsize(self, width=None, height=None):
        self._min_size = (width, height)

    def update(self):
        """Simulate window update - does nothing in mock."""
        pass

    def mainloop(self):
        """Simulate mainloop - returns immediately in mock."""
        pass

    def destroy(self):
        """Simulate window destruction."""
        self._destroyed = True

    def winfo_width(self):
        return 100

    def winfo_height(self):
        return 50


class MockFrame:
    """Mock Tkinter.Frame widget."""

    def __init__(self, master=None, *args, **kwargs):
        self._master = master
        self._grid_info = {}

    def grid(self, **kwargs):
        self._grid_info.update(kwargs)


class MockEntry:
    """Mock Tkinter.Entry widget that simulates text input/output."""

    def __init__(self, master=None, *args, **kwargs):
        self._master = master
        self._text = ""
        self._width = kwargs.get('width', 20)

    def insert(self, index, text):
        """Insert text at the given index."""
        if index == 0:
            self._text = text + self._text
        else:
            self._text += text

    def delete(self, first, last=None):
        """Delete text from first to last index.
        
        Handles both string 'end' and tkinter.END constant for compatibility.
        """
        # Handle tkinter.END constant or string 'end'
        if last is None:
            self._text = self._text[:first]
        elif last == END or (isinstance(last, str) and last == 'end'):
            self._text = self._text[:first]
        else:
            self._text = self._text[:first] + self._text[last:]

    def get(self):
        """Get the current text value."""
        return self._text

    def grid(self, **kwargs):
        """Mock grid layout - does nothing."""
        pass


class MockButton:
    """Mock Tkinter.Button widget."""

    def __init__(self, master=None, *args, **kwargs):
        self._master = master
        self._text = kwargs.get('text', "")
        self._command = kwargs.get('command')
        self._width = kwargs.get('width', 10)

    def grid(self, **kwargs):
        """Mock grid layout - does nothing."""
        pass


class MockToplevel(MockTk):
    """Mock Toplevel window."""
    pass


# Constants used in tkinter
END = "end"


def setup_gui_mocks():
    """
    Set up mock GUI components for headless testing.

    This function creates mock versions of all GUI components used in the
    calculator application, allowing tests to run without a display.

    Returns:
        tuple: (mock_main_window, mock_result_entry) for test assertions
    """
    # Create mock components
    mock_window = MockTk()
    mock_result = MockEntry()

    return mock_window, mock_result


@contextmanager
def patch_tkinter():
    """
    Context manager to patch tkinter with mock implementations.

    Usage:
        with patch_tkinter():
            # Your test code here
            pass
    """
    # Create patch decorators for all tkinter components
    patches = [
        patch('tkinter.Tk', new_callable=MagicMock(return_value=MockTk())),
        patch('tkinter.Frame', new_callable=MagicMock(return_value=MockFrame())),
        patch('tkinter.Entry', new_callable=MagicMock(return_value=MockEntry())),
        patch('tkinter.Button', new_callable=MagicMock(return_value=MockButton())),
        patch('tkinter.END', END),
    ]

    # Start all patches
    for p in patches:
        p.start()

    try:
        yield
    finally:
        # Stop all patches in reverse order
        for p in reversed(patches):
            p.stop()


def reset_gui_state():
    """
    Reset the global GUI state in the calculator app.

    This should be called between tests to ensure clean state.
    Resets the calculator instance and clears all global GUI references so
    that no stale widget state persists across tests.

    Note: the real ``initialize_gui`` is never invoked here.  Production
    functions guard their calls with ``if result is None`` and only trigger
    ``initialize_gui()`` lazily, so keeping ``result = None`` together with
    the ``tkinter`` patches installed by the caller is sufficient to prevent
    any real widget creation during tests.  Callers that need an absolute
    guarantee should also patch ``SimplePythonCalculator.gui.app.initialize_gui``
    (see ``tests/test_calculator_gui.py`` setUp()).
    """
    from SimplePythonCalculator.gui import app

    # Reset GUI references to None so lazy initialize_gui() paths start fresh
    app.result = None
    app.main_window = None
    app.button_frame = None
    app.result_frame = None
    # Reset calculator state to initial values
    app.CALC.__init__()


# For use with unittest.mock.patch in decorators
class TkinterMockPatcher:
    """
    Utility class to set up and tear down tkinter mocks for testing.

    Usage:
        patcher = TkinterMockPatcher()

        def setUp(self):
            patcher.start()

        def tearDown(self):
            patcher.stop()
    """

    def __init__(self):
        self._patches = []
        self._original_values = {}
        self.mock_window = None
        self.mock_result = None

    def start(self):
        """Start patching tkinter components."""
        import tkinter
        from SimplePythonCalculator.gui import app

        # Store original values before patching
        self._original_values['tk_Tk'] = tkinter.Tk
        self._original_values['tk_Frame'] = tkinter.Frame
        self._original_values['tk_Entry'] = tkinter.Entry
        self._original_values['tk_Button'] = tkinter.Button
        self._original_values['tk_END'] = tkinter.END
        self._original_values['app_result'] = app.result
        self._original_values['app_main_window'] = app.main_window
        self._original_values['app_button_frame'] = app.button_frame
        self._original_values['app_result_frame'] = app.result_frame

        self.mock_window, self.mock_result = setup_gui_mocks()

        self._patches = [
            patch('tkinter.Tk', return_value=self.mock_window),
            patch('tkinter.Frame', return_value=MockFrame()),
            patch('tkinter.Entry', return_value=self.mock_result),
            patch('tkinter.Button', return_value=MockButton()),
            patch('tkinter.END', END),
            patch('SimplePythonCalculator.gui.app.result', self.mock_result),
            patch('SimplePythonCalculator.gui.app.main_window', self.mock_window),
        ]

        for p in self._patches:
            p.start()

    def stop(self):
        """Stop patching tkinter components and restore original values."""
        # Stop all patches - patch.stop() handles restoration automatically
        for p in reversed(self._patches):
            p.stop()
        self._patches.clear()
        self._original_values.clear()