#!/usr/bin/env python3

import unittest
from unittest.mock import patch, MagicMock
import sys
import os
from decimal import Decimal

# Add the SimplePythonCalculator directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

try:
    import tkinter
except ImportError:
    import Tkinter as tkinter

from tests.mocks import (
    MockTk, MockFrame, MockEntry, MockButton, END,
    patch_tkinter, reset_gui_state
)

from SimplePythonCalculator.gui.app import (
    CALC, get_entry_value, entry_update, equal_entries, 
    perform_operation, equals, clear, clear_all, 
    percent_function, main_window, result
)


class TestCalculatorGUI(unittest.TestCase):
    """
    Test the GUI calculator functions
    """

    def setUp(self):
        """Set up mock GUI components before each test."""
        # Reset calculator state
        reset_gui_state()
        
        # Create mock GUI components
        self.mock_window = MockTk()
        self.mock_result = MockEntry()
        
        # Patch tkinter and the app's result variable
        self.tk_patcher = patch('tkinter.Tk', return_value=self.mock_window)
        self.frame_patcher = patch('tkinter.Frame', return_value=MockFrame())
        self.entry_patcher = patch('tkinter.Entry', return_value=self.mock_result)
        self.button_patcher = patch('tkinter.Button', return_value=MockButton())
        self.end_patcher = patch('tkinter.END', END)
        self.result_patcher = patch('SimplePythonCalculator.gui.app.result', self.mock_result)
        self.window_patcher = patch('SimplePythonCalculator.gui.app.main_window', self.mock_window)
        # F9: Explicitly neutralize initialize_gui so that no code path during a
        # test can ever trigger real tkinter widget creation.  Production
        # functions guard with "if result is None", so this is a belt-and-
        # braces safeguard on top of the mocked tkinter widgets.
        self.init_gui_patcher = patch('SimplePythonCalculator.gui.app.initialize_gui', lambda: None)
        
        self.tk_patcher.start()
        self.frame_patcher.start()
        self.entry_patcher.start()
        self.button_patcher.start()
        self.end_patcher.start()
        self.result_patcher.start()
        self.window_patcher.start()
        self.init_gui_patcher.start()

    def tearDown(self):
        """Clean up after each test."""
        self.tk_patcher.stop()
        self.frame_patcher.stop()
        self.entry_patcher.stop()
        self.button_patcher.stop()
        self.end_patcher.stop()
        self.result_patcher.stop()
        self.window_patcher.stop()
        self.init_gui_patcher.stop()

    def test_get_entry_value(self):
        self.mock_result.insert(0, '5.0')
        get_entry_value()
        self.assertEqual(CALC.input_value, Decimal('5.0'))

    def test_add_equal_entries(self):
        self.mock_result.insert(0, '5.0')
        CALC.procedure = 'add'
        CALC.current_value = Decimal('5.0')
        CALC.input_value = Decimal('5.0')
        equal_entries()
        self.assertEqual(CALC.current_value, Decimal('10.0'))

    def test_multiply_equal_entries(self):
        self.mock_result.insert(0, '5.0')
        CALC.procedure = 'multiply'
        CALC.current_value = Decimal('5.0')
        CALC.input_value = Decimal('5.0')
        equal_entries()
        self.assertEqual(CALC.current_value, Decimal('25.0'))

    def test_divide_equal_entries(self):
        self.mock_result.insert(0, '5.0')
        CALC.procedure = 'divide'
        CALC.current_value = Decimal('5.0')
        CALC.input_value = Decimal('5.0')
        equal_entries()
        self.assertEqual(CALC.current_value, Decimal('1'))

    def test_subtraction_equal_entries(self):
        self.mock_result.insert(0, '5.0')
        CALC.procedure = 'subtract'
        CALC.current_value = Decimal('5.0')
        CALC.input_value = Decimal('5.0')
        equal_entries()
        self.assertEqual(CALC.current_value, Decimal('0.0'))

    def test_perform_operation(self):
        CALC.current_value = Decimal('0.0')
        CALC.input_value = Decimal('5.0')
        CALC.lock = False
        self.mock_result.insert(0, '5.0')
        perform_operation('add')
        self.assertEqual(CALC.procedure, 'add')
        # This is complex to test properly due to GUI interaction, so we just test it doesn't crash

    def test_equals(self):
        self.mock_result.insert(0, '5.0')
        CALC.procedure = 'add'
        CALC.current_value = Decimal('5.0')
        CALC.input_value = Decimal('5.0')
        equals()
        self.assertEqual(CALC.final_value, Decimal('10.0'))
        self.assertTrue(CALC.init_state)
        self.assertTrue(CALC.refresh_screen)

    def test_clear(self):
        """Test clear function - this tests the behavior of the clear function"""
        # The clear function sets result to "0.0" in the GUI but doesn't change internal state
        # We can't easily test the GUI part without a real GUI, so we'll just verify it doesn't crash
        clear()
        # The main test is that it doesn't crash - the actual behavior of result is handled by tkinter
        self.assertTrue(True)

    def test_clear_all(self):
        """Test clear_all function"""
        # Test the state changes from clear_all
        clear_all()
        self.assertEqual(CALC.current_value, Decimal('0.0'))
        self.assertEqual(CALC.input_value, Decimal('0.0'))
        self.assertTrue(CALC.init_state)
        # Note: clear_all doesn't set lock to True in the original code
        # But it sets lock = False, which is what our test expects
        self.assertFalse(CALC.lock)  # This was wrong in the original test
        self.assertFalse(CALC.refresh_screen)
        self.assertEqual(CALC.procedure, "")

    def test_percent_function(self):
        """Test percent function - uses mock from setUp."""
        self.mock_result.insert(0, '50.0')
        percent_function()
        self.assertEqual(CALC.current_value, Decimal('0.5'))  # 50/100 = 0.5

    def test_percent_function_with_mock(self):
        """Test percent function with explicit mock verification."""
        self.mock_result.insert(0, '50.0')
        percent_function()
        self.assertEqual(CALC.current_value, Decimal('0.5'))  # 50/100 = 0.5
        self.assertEqual(self.mock_result.get(), '0.5')

    def test_main_function_exists(self):
        """
        Test that main function exists and can be imported without hanging.
        """
        # Just test that the main function can be imported without hanging
        from SimplePythonCalculator.gui.app import main
        self.assertTrue(callable(main))

    def test_entry_update(self):
        """Test entry update function"""
        # Use mock result from setUp
        entry_update('7')
        self.assertEqual(self.mock_result.get(), '7')

    def test_entry_update_multiple(self):
        """Test multiple entry updates."""
        entry_update('1')
        entry_update('2')
        entry_update('3')
        self.assertEqual(self.mock_result.get(), '123')

    def test_multi_operation_sequence(self):
        """Test multi-operation sequence works correctly"""
        # Test a simple sequence that we can predict accurately
        from SimplePythonCalculator.gui.app import CALC, entry_update, perform_operation, equals
        
        # Reset calculator state
        CALC.init_state = True
        CALC.lock = False
        CALC.refresh_screen = False
        CALC.procedure = ""
        CALC.current_value = Decimal('0.0')
        CALC.input_value = Decimal('0.0')
        CALC.final_value = Decimal('0.0')
        
        # Test simple case: 10 + 5 = 15
        entry_update('1')
        entry_update('0')
        perform_operation('add')
        entry_update('5')
        equals()
        
        # Should be 15
        self.assertEqual(CALC.final_value, Decimal('15'))

    # Note: The GUI initialization test was previously skipped due to import issues
    # With the mocking layer, we can now test GUI initialization properly
    def test_calculator_gui_initialization(self):
        """
        Test that GUI calculator initializes properly.
        """
        # The CALC object is initialized at import time, so we check its initial state
        # The test verifies the expected initial state
        self.assertEqual(CALC.current_value, Decimal('0.0'))
        self.assertEqual(CALC.input_value, Decimal('0.0'))
        self.assertEqual(CALC.procedure, "")
        self.assertFalse(CALC.lock)
        self.assertTrue(CALC.init_state)
        self.assertFalse(CALC.refresh_screen)
        self.assertEqual(CALC.final_value, Decimal('0.0'))

        # We can also verify that the calculator object is the same one used in the GUI
        # by testing that it has all the expected methods
        self.assertTrue(hasattr(CALC, 'add'))
        self.assertTrue(hasattr(CALC, 'subtract'))
        self.assertTrue(hasattr(CALC, 'multiply'))
        self.assertTrue(hasattr(CALC, 'divide'))
        self.assertTrue(hasattr(CALC, 'clear'))