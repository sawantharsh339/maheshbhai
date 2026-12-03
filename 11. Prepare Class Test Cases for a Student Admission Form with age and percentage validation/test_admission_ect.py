import unittest


def validate_admission(age_input, percentage_input):
    """
    Validates Student Admission Form inputs based on Equivalence Partitions:
      - Age: integer in [17, 25]
      - Percentage: float/int in [50.0, 100.0]
    """
    if age_input is None or str(age_input).strip() == "":
        return "Rejected: Age is required"
    try:
        age = int(age_input)
    except (ValueError, TypeError):
        return "Rejected: Age must be numeric"

    if age < 17:
        return "Rejected: Age below 17"
    if age > 25:
        return "Rejected: Age above 25"

    if percentage_input is None or str(percentage_input).strip() == "":
        return "Rejected: Percentage is required"
    try:
        pct = float(percentage_input)
    except (ValueError, TypeError):
        return "Rejected: Percentage must be numeric"

    if pct < 50.0:
        return "Rejected: Percentage below 50%"
    if pct > 100.0:
        return "Rejected: Percentage above 100%"

    return "Admission Accepted"


class TestAdmissionEquivalenceClasses(unittest.TestCase):
    def test_tc01_valid_admission(self):
        self.assertEqual(validate_admission(20, 75.5), "Admission Accepted")

    def test_tc02_age_below_min(self):
        self.assertEqual(validate_admission(15, 75.5), "Rejected: Age below 17")

    def test_tc03_age_above_max(self):
        self.assertEqual(validate_admission(28, 75.5), "Rejected: Age above 25")

    def test_tc04_age_non_numeric(self):
        self.assertEqual(validate_admission("abc", 75.5), "Rejected: Age must be numeric")

    def test_tc05_age_empty(self):
        self.assertEqual(validate_admission("", 75.5), "Rejected: Age is required")

    def test_tc06_pct_below_min(self):
        self.assertEqual(validate_admission(20, 42.0), "Rejected: Percentage below 50%")

    def test_tc07_pct_above_max(self):
        self.assertEqual(validate_admission(20, 105.0), "Rejected: Percentage above 100%")

    def test_tc08_pct_non_numeric(self):
        self.assertEqual(validate_admission(20, "xyz"), "Rejected: Percentage must be numeric")

    def test_tc09_pct_empty(self):
        self.assertEqual(validate_admission(20, ""), "Rejected: Percentage is required")

    def test_tc10_both_invalid(self):
        self.assertEqual(validate_admission(14, 35.0), "Rejected: Age below 17")


if __name__ == "__main__":
    unittest.main(verbosity=2)