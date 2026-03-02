"""Tests for calculator operations."""
import unittest
from calculator.operations import add, subtract, multiply, divide


class TestAdd(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-4, -6), -10)

    def test_mixed_signs(self):
        self.assertEqual(add(-1, 5), 4)

    def test_floats(self):
        self.assertAlmostEqual(add(1.5, 2.5), 4.0)

    def test_zero(self):
        self.assertEqual(add(0, 7), 7)


class TestSubtract(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(subtract(10, 4), 6)

    def test_negative_result(self):
        self.assertEqual(subtract(3, 8), -5)

    def test_floats(self):
        self.assertAlmostEqual(subtract(5.5, 2.0), 3.5)

    def test_zero(self):
        self.assertEqual(subtract(0, 0), 0)


class TestMultiply(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_negative_numbers(self):
        self.assertEqual(multiply(-2, 5), -10)

    def test_zero(self):
        self.assertEqual(multiply(100, 0), 0)

    def test_floats(self):
        self.assertAlmostEqual(multiply(2.5, 4), 10.0)


class TestDivide(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(divide(10, 2), 5.0)

    def test_float_result(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_negative(self):
        self.assertEqual(divide(-9, 3), -3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError) as ctx:
            divide(5, 0)
        self.assertIn("Cannot divide by zero", str(ctx.exception))

    def test_divide_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0.0)


if __name__ == "__main__":
    unittest.main()
