import unittest


def validate_railway_booking(age, qty):
    """Validate passenger age (1..120) and ticket quantity (1..6)."""
    if age is None or str(age).strip() == "" or qty is None or str(qty).strip() == "":
        return "Rejected: Missing Input"

    if isinstance(age, bool) or isinstance(qty, bool):
        return "Rejected: Invalid Input Type"

    try:
        age_val = int(age)
        qty_val = int(qty)
    except (ValueError, TypeError):
        return "Rejected: Invalid Input Type"

    if age_val < 1:
        return "Rejected: Age below 1"
    if age_val > 120:
        return "Rejected: Age above 120"
    if qty_val < 1:
        return "Rejected: Qty below 1"
    if qty_val > 6:
        return "Rejected: Qty above 6"

    return "Booking Confirmed"


class TestRailwayTicketBookingECTBVA(unittest.TestCase):
    def test_tc01_nominal_valid(self):
        self.assertEqual(validate_railway_booking(35, 3), "Booking Confirmed")

    def test_tc02_age_min_minus_1(self):
        self.assertEqual(validate_railway_booking(0, 3), "Rejected: Age below 1")

    def test_tc03_age_min(self):
        self.assertEqual(validate_railway_booking(1, 3), "Booking Confirmed")

    def test_tc04_age_min_plus_1(self):
        self.assertEqual(validate_railway_booking(2, 3), "Booking Confirmed")

    def test_tc05_age_max_minus_1(self):
        self.assertEqual(validate_railway_booking(119, 3), "Booking Confirmed")

    def test_tc06_age_max(self):
        self.assertEqual(validate_railway_booking(120, 3), "Booking Confirmed")

    def test_tc07_age_max_plus_1(self):
        self.assertEqual(validate_railway_booking(121, 3), "Rejected: Age above 120")

    def test_tc08_qty_min_minus_1(self):
        self.assertEqual(validate_railway_booking(35, 0), "Rejected: Qty below 1")

    def test_tc09_qty_min(self):
        self.assertEqual(validate_railway_booking(35, 1), "Booking Confirmed")

    def test_tc10_qty_min_plus_1(self):
        self.assertEqual(validate_railway_booking(35, 2), "Booking Confirmed")

    def test_tc11_qty_max_minus_1(self):
        self.assertEqual(validate_railway_booking(35, 5), "Booking Confirmed")

    def test_tc12_qty_max(self):
        self.assertEqual(validate_railway_booking(35, 6), "Booking Confirmed")

    def test_tc13_qty_max_plus_1(self):
        self.assertEqual(validate_railway_booking(35, 7), "Rejected: Qty above 6")

    def test_tc14_non_numeric_age(self):
        self.assertEqual(validate_railway_booking("abc", 2), "Rejected: Invalid Input Type")


if __name__ == "__main__":
    unittest.main(verbosity=2)