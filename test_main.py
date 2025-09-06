import unittest
from unittest.mock import patch, MagicMock
from io import StringIO

from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        self.assertEqual(self.calculator.add(5, 3), 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_add_negative_numbers(self):
        self.assertEqual(self.calculator.add(-5, -3), -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_mixed_numbers(self):
        self.assertEqual(self.calculator.add(5, -3), 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_add_zero(self):
        self.assertEqual(self.calculator.add(5, 0), 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_positive_numbers(self):
        self.assertEqual(self.calculator.subtract(5, 3), 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        self.assertEqual(self.calculator.subtract(-5, -3), -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_mixed_numbers(self):
        self.assertEqual(self.calculator.subtract(5, -3), 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_zero(self):
        self.assertEqual(self.calculator.subtract(5, 0), 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_positive_numbers(self):
        self.assertEqual(self.calculator.multiply(5, 3), 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        self.assertEqual(self.calculator.multiply(-5, -3), 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_mixed_numbers(self):
        self.assertEqual(self.calculator.multiply(5, -3), -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_zero(self):
        self.assertEqual(self.calculator.multiply(5, 0), 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        self.assertEqual(self.calculator.divide(15, 3), 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_negative_numbers(self):
        self.assertEqual(self.calculator.divide(-15, -3), 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_mixed_numbers(self):
        self.assertEqual(self.calculator.divide(15, -3), -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0)

    def test_getResult(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.ui = CalculatorUI()

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_addition_operation(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "5.0 + 3.0 = 8.0\nThank you for using Calculator!"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtraction_operation(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "5.0 - 3.0 = 2.0\nThank you for using Calculator!"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiplication_operation(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "5.0 * 3.0 = 15.0\nThank you for using Calculator!"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '6', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_operation(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "6.0 / 3.0 = 2.0\nThank you for using Calculator!"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['4', '6', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_division_by_zero_error(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Error: Cannot divide by zero"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Calculator cleared!\nThank you for using Calculator!"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['invalid', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Invalid choice! Please enter 1-6.\nThank you for using Calculator!"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['1', 'invalid', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Please enter a valid number!"
        self.assertIn(expected_output, mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_exit(self, mock_stdout, mock_input):
        self.ui.start()
        expected_output = "Thank you for using Calculator!"
        self.assertIn(expected_output, mock_stdout.getvalue())

if __name__ == '__main__':
    unittest.main()