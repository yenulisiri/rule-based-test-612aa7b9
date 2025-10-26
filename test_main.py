import unittest
from unittest.mock import patch, MagicMock, call
from typing import Callable
from main import Button, Display, CalculatorSystem, CalculatorUI

class TestButton(unittest.TestCase):
    def test_button_init(self):
        button = Button(label="1", actionCommand="1", type="DIGIT")
        self.assertEqual(button.label, "1")
        self.assertEqual(button.actionCommand, "1")
        self.assertEqual(button.type, "DIGIT")
        self.assertIsNone(button._click_handler)

    @patch('builtins.print')
    def test_onclick_no_handler(self, mock_print):
        button = Button(label="Test")
        button.onClick()
        mock_print.assert_called_once_with("Button 'Test' clicked, but no handler registered.")

    @patch('builtins.print')
    def test_onclick_unhandled_type(self, mock_print):
        handler = MagicMock()
        button = Button(label="Test", type="UNKNOWN", _click_handler=handler)
        button.onClick()
        mock_print.assert_called_once_with("Button 'Test' clicked with unhandled type 'UNKNOWN'.")
        handler.assert_not_called()

    def test_onclick_digit(self):
        handler = MagicMock()
        button = Button(label="1", actionCommand="1", type="DIGIT", _click_handler=handler)
        button.onClick()
        handler.assert_called_once_with("1")

    def test_onclick_operator(self):
        handler = MagicMock()
        button = Button(label="+", actionCommand="+", type="OPERATOR", _click_handler=handler)
        button.onClick()
        handler.assert_called_once_with("+")

    def test_onclick_decimal(self):
        handler = MagicMock()
        button = Button(label=".", type="DECIMAL", _click_handler=handler)
        button.onClick()
        handler.assert_called_once()

    def test_onclick_equals(self):
        handler = MagicMock()
        button = Button(label="=", type="EQUALS", _click_handler=handler)
        button.onClick()
        handler.assert_called_once()

    def test_onclick_clear(self):
        handler = MagicMock()
        button = Button(label="C", type="CLEAR", _click_handler=handler)
        button.onClick()
        handler.assert_called_once()


class TestDisplay(unittest.TestCase):
    def test_display_init(self):
        display = Display()
        self.assertEqual(display.currentText, "")
        display = Display(currentText="123")
        self.assertEqual(display.currentText, "123")

    def test_set_text(self):
        display = Display()
        display.setText("456")
        self.assertEqual(display.currentText, "456")


class TestCalculatorSystem(unittest.TestCase):
    def setUp(self):
        self.display = Display()
        self.calculator = CalculatorSystem(maxDigits=10, displayRef=self.display)

    def test_process_digit(self):
        self.calculator.processDigit("1")
        self.assertEqual(self.calculator.currentInput, "1")
        self.assertEqual(self.calculator.displayValue, "1")
        self.assertEqual(self.display.currentText, "1")

        self.calculator.waitingForNewInput = True
        self.calculator.processDigit("2")
        self.assertEqual(self.calculator.currentInput, "2")
        self.assertEqual(self.calculator.displayValue, "2")
        self.assertEqual(self.display.currentText, "2")

    def test_process_digit_overflow(self):
        self.calculator.currentInput = "1234567890"
        self.calculator.processDigit("1")
        self.assertTrue(self.calculator.isErrorState)
        self.assertEqual(self.calculator.displayValue, "Overflow")
        self.assertEqual(self.display.currentText, "Overflow")

    def test_process_operator(self):
        self.calculator.currentInput = "5"
        self.calculator.processOperator("+")
        self.assertEqual(self.calculator.storedOperand, 5.0)
        self.assertEqual(self.calculator.currentOperator, "+")
        self.assertTrue(self.calculator.waitingForNewInput)
        self.assertEqual(self.calculator.displayValue, "5.0 +")
        self.assertEqual(self.display.currentText, "5.0 +")

        self.calculator.currentInput = "3"
        self.calculator.processOperator("*") # Triggers Calculation
        self.assertEqual(self.calculator.storedOperand, 8.0) # Previously, it was 5 + 3 = 8
        self.assertEqual(self.calculator.currentOperator, "*")
        self.assertTrue(self.calculator.waitingForNewInput)
        self.assertEqual(self.calculator.displayValue, "8.0 *")
        self.assertEqual(self.display.currentText, "8.0 *")
        self.assertEqual(self.calculator.lastResult, 8.0)

    def test_process_operator_value_error(self):
        self.calculator.currentInput = "."
        self.calculator.processOperator("+")
        self.assertTrue(self.calculator.isErrorState)
        self.assertEqual(self.calculator.displayValue, "Overflow")
        self.assertEqual(self.display.currentText, "Overflow")

    def test_process_decimal(self):
        self.calculator.processDecimal()
        self.assertEqual(self.calculator.currentInput, "0.")
        self.assertEqual(self.calculator.displayValue, "0.")
        self.assertEqual(self.display.currentText, "0.")

        self.calculator.processDecimal()
        self.assertEqual(self.calculator.currentInput, "0.")
        self.assertEqual(self.calculator.displayValue, "0.")
        self.assertEqual(self.display.currentText, "0.")

        self.calculator.waitingForNewInput = True
        self.calculator.processDecimal()
        self.assertEqual(self.calculator.currentInput, "0.")
        self.assertEqual(self.calculator.displayValue, "0.")
        self.assertEqual(self.display.currentText, "0.")
        self.assertFalse(self.calculator.waitingForNewInput)

    def test_process_equals(self):
        self.calculator.currentInput = "3"
        self.calculator.storedOperand = 5.0
        self.calculator.currentOperator = "+"
        self.calculator.processEquals()
        self.assertEqual(self.calculator.currentInput, "8.0")
        self.assertEqual(self.calculator.storedOperand, 8.0)
        self.assertIsNone(self.calculator.currentOperator)
        self.assertTrue(self.calculator.waitingForNewInput)
        self.assertEqual(self.calculator.displayValue, "8.0")
        self.assertEqual(self.display.currentText, "8.0")
        self.assertEqual(self.calculator.lastResult, 8.0)

    def test_process_equals_no_operator(self):
        self.calculator.currentInput = "5"
        self.calculator.processEquals()
        self.assertEqual(self.display.currentText, "5")
        self.assertEqual(self.calculator.displayValue, '5')

    def test_process_equals_value_error(self):
        self.calculator.currentInput = "."
        self.calculator.storedOperand = 5.0
        self.calculator.currentOperator = "+"
        self.calculator.processEquals()
        self.assertTrue(self.calculator.isErrorState)
        self.assertEqual(self.calculator.displayValue, "Overflow")
        self.assertEqual(self.display.currentText, "Overflow")

    def test_process_clear(self):
        self.calculator.currentInput = "5"
        self.calculator.storedOperand = 5.0
        self.calculator.currentOperator = "+"
        self.calculator.isErrorState = True
        self.calculator.waitingForNewInput = True
        self.calculator.processClear()
        self.assertEqual(self.calculator.currentInput, "")
        self.assertIsNone(self.calculator.storedOperand)
        self.assertIsNone(self.calculator.currentOperator)
        self.assertFalse(self.calculator.isErrorState)
        self.assertFalse(self.calculator.waitingForNewInput)
        self.assertEqual(self.calculator.displayValue, "")
        self.assertEqual(self.display.currentText, "")

    def test_handle_division_by_zero(self):
        self.calculator.handleDivisionByZero()
        self.assertTrue(self.calculator.isErrorState)
        self.assertEqual(self.calculator.displayValue, "Error: Divide by Zero")
        self.assertEqual(self.display.currentText, "Error: Divide by Zero")

    def test_handle_overflow(self):
        self.calculator.handleOverflow()
        self.assertTrue(self.calculator.isErrorState)
        self.assertEqual(self.calculator.displayValue, "Overflow")
        self.assertEqual(self.display.currentText, "Overflow")

    def test_update_display(self):
        self.calculator.updateDisplay("123")
        self.assertEqual(self.display.currentText, "123")

    def test_update_display_overflow_integer(self):
        self.calculator.updateDisplay("12345678901")
        self.assertTrue(self.calculator.isErrorState)
        self.assertEqual(self.calculator.displayValue, "Overflow")
        self.assertEqual(self.display.currentText, "Overflow")

    def test_update_display_overflow_decimal_integer_part(self):
        self.calculator.updateDisplay("12345678901.1")
        self.assertTrue(self.calculator.isErrorState)
        self.assertEqual(self.calculator.displayValue, "Overflow")
        self.assertEqual(self.display.currentText, "Overflow")

    def test_update_display_overflow_decimal_total_length(self):
        self.calculator.updateDisplay("1.12345678901")
        self.assertEqual(self.display.currentText, "1.1234567890")

    def test_update_display_is_error_state(self):
        self.calculator.isErrorState = True
        self.calculator.updateDisplay("123")
        self.assertEqual(self.display.currentText, "")
    def test_process_digit_error_state(self):
        self.calculator.isErrorState = True
        self.calculator.processDigit("5")
        self.assertFalse(self.calculator.isErrorState)
        self.assertEqual(self.calculator.currentInput, "")
        self.assertIsNone(self.calculator.storedOperand)
        self.assertIsNone(self.calculator.currentOperator)
        self.assertFalse(self.calculator.waitingForNewInput)

    def test_process_decimal_error_state(self):
        self.calculator.isErrorState = True
        self.calculator.processDecimal()
        self.assertFalse(self.calculator.isErrorState)
        self.assertEqual(self.calculator.currentInput, "")
        self.assertIsNone(self.calculator.storedOperand)
        self.assertIsNone(self.calculator.currentOperator)
        self.assertFalse(self.calculator.waitingForNewInput)

    def test_process_operator_error_state(self):
        self.calculator.isErrorState = True
        self.calculator.processOperator("+")
        self.assertTrue(self.calculator.isErrorState)
        self.assertIsNone(self.calculator.currentOperator)
        self.assertIsNone(self.calculator.storedOperand)

    def test_process_equals_error_state(self):
        self.calculator.isErrorState = True
        self.calculator.processEquals()
        self.assertTrue(self.calculator.isErrorState)
        self.assertIsNone(self.calculator.currentOperator)
        self.assertIsNone(self.calculator.storedOperand)
class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator_system = CalculatorSystem(maxDigits=10)
        self.display_component = Display()
        self.ui = CalculatorUI(self.calculator_system, self.display_component)
        self.ui.button_instances = {}
        self.ui.createButtons()

    def test_create_buttons(self):
        self.ui.button_instances = {}
        self.ui.createButtons()
        self.assertEqual(len(self.ui.button_instances), 17)
        self.assertIsInstance(self.ui.button_instances['7'], Button)
        self.assertEqual(self.ui.button_instances['7'].label, '7')
        self.assertEqual(self.ui.button_instances['7'].type, 'DIGIT')

    def test_register_listeners(self):
        self.calculator_system.processDigit = MagicMock()
        self.calculator_system.processOperator = MagicMock()
        self.calculator_system.processDecimal = MagicMock()
        self.calculator_system.processEquals = MagicMock()
        self.calculator_system.processClear = MagicMock()

        self.ui.registerListeners()

        self.assertIsNotNone(self.ui.button_instances['7']._click_handler)
        self.ui.button_instances['7']._click_handler()
        self.calculator_system.processDigit.assert_called_once_with('7')

        self.assertIsNotNone(self.ui.button_instances['+']._click_handler)
        self.ui.button_instances['+']._click_handler()
        self.calculator_system.processOperator.assert_called_once_with('+')

        self.assertIsNotNone(self.ui.button_instances['.']._click_handler)
        self.ui.button_instances['.']._click_handler()
        self.calculator_system.processDecimal.assert_called_once()

        self.assertIsNotNone(self.ui.button_instances['=']._click_handler)
        self.ui.button_instances['=']._click_handler()
        self.calculator_system.processEquals.assert_called_once()

        self.assertIsNotNone(self.ui.button_instances['C']._click_handler)
        self.ui.button_instances['C']._click_handler()
        self.calculator_system.processClear.assert_called_once()

    def test_update_display(self):
        self.ui.updateDisplay("test")
        self.assertEqual(self.display_component.currentText, "test")