"""Tests for calculator.py. Run: python -m unittest test_calculator.py"""

import unittest

from calculator import add, subtract, multiply, divide


class TestAdd(unittest.TestCase):
    def test_two_positives(self):
        self.assertEqual(add(2, 3), 5)

    def test_with_zero(self):
        self.assertEqual(add(0, 7), 7)

    def test_negative_numbers(self):
        self.assertEqual(add(-4, -6), -10)

    def test_mixed_signs(self):
        self.assertEqual(add(-3, 10), 7)


class TestSubtract(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(subtract(10, 3), 7)

    def test_result_negative(self):
        self.assertEqual(subtract(3, 10), -7)

    def test_with_zero(self):
        self.assertEqual(subtract(5, 0), 5)


class TestMultiply(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(multiply(4, 5), 20)

    def test_by_zero(self):
        self.assertEqual(multiply(123, 0), 0)

    def test_negative(self):
        self.assertEqual(multiply(-2, 3), -6)


class TestDivide(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(divide(10, 2), 5)

    def test_float_result(self):
        self.assertAlmostEqual(divide(1, 3), 0.3333333, places=6)  # 1/3 not exact in binary

    def test_negative_result(self):
        self.assertEqual(divide(-9, 3), -3)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            divide(5, 0)


if __name__ == "__main__":
    unittest.main()
