"""
Experiment 13: Unit Test Suite using Special Value Testing
Covers Zero Values, Negative Numbers, and Large Values
Subject: Software Engineering Practices (CSLOR2PC302)
Workstation: SAKEC-CYBER-PC11
"""
import unittest
from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):
    def test_tc01_add_zeros(self):
        self.assertEqual(add(0, 0), 0)

    def test_tc02_sub_zero(self):
        self.assertEqual(subtract(15, 0), 15)

    def test_tc03_mul_by_zero(self):
        self.assertEqual(multiply(25, 0), 0)

    def test_tc04_div_zero_numerator(self):
        self.assertEqual(divide(0, 10), 0.0)

    def test_tc05_div_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    def test_tc06_add_negatives(self):
        self.assertEqual(add(-15, -25), -40)

    def test_tc07_mul_negatives(self):
        self.assertEqual(multiply(-6, -7), 42)

    def test_tc08_div_negatives(self):
        self.assertEqual(divide(-20, 4), -5.0)

    def test_tc09_large_addition(self):
        self.assertEqual(add(1000000000, 2000000000), 3000000000)

    def test_tc10_large_multiplication(self):
        self.assertEqual(multiply(1000000, 1000000), 1000000000000)


if __name__ == "__main__":
    unittest.main(verbosity=2)