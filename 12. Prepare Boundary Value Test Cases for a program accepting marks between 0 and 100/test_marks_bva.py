"""
Experiment 12: Boundary Value Analysis (BVA) for Marks Validation (0 to 100)
Subject: Software Engineering Practices (CSLOR2PC302)
Workstation: SAKEC-CYBER-PC11
"""
import unittest


def evaluate_marks(marks_input):
    """Evaluates student marks within valid boundary [0, 100]."""
    if marks_input is None or str(marks_input).strip() == "":
        return "Invalid Input"
    if isinstance(marks_input, bool):
        return "Invalid Input"
    try:
        if isinstance(marks_input, float) and not marks_input.is_integer():
            return "Invalid Input"
        marks = int(str(marks_input).strip())
    except (ValueError, TypeError):
        return "Invalid Input"

    if marks < 0 or marks > 100:
        return "Invalid Input"
    if marks < 40:
        return "Fail / F Grade"
    if marks < 60:
        return "Pass / C Grade"
    if marks < 80:
        return "Pass / B Grade"
    return "Pass / O Grade"


class TestMarksBVA(unittest.TestCase):
    def test_tc01_below_min(self):
        self.assertEqual(evaluate_marks(-1), "Invalid Input")

    def test_tc02_at_min(self):
        self.assertEqual(evaluate_marks(0), "Fail / F Grade")

    def test_tc03_above_min(self):
        self.assertEqual(evaluate_marks(1), "Fail / F Grade")

    def test_tc04_nominal(self):
        self.assertEqual(evaluate_marks(50), "Pass / C Grade")

    def test_tc05_below_max(self):
        self.assertEqual(evaluate_marks(99), "Pass / O Grade")

    def test_tc06_at_max(self):
        self.assertEqual(evaluate_marks(100), "Pass / O Grade")

    def test_tc07_above_max(self):
        self.assertEqual(evaluate_marks(101), "Invalid Input")

    def test_tc08_non_numeric(self):
        self.assertEqual(evaluate_marks("abc"), "Invalid Input")

    def test_tc09_empty_input(self):
        self.assertEqual(evaluate_marks(""), "Invalid Input")


if __name__ == "__main__":
    unittest.main(verbosity=2)