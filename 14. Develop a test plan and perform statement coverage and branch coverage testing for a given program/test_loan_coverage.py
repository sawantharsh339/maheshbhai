"""
Experiment 14: Unit Tests achieving 100% Statement & Branch Coverage
Subject: Software Engineering Practices (CSLOR2PC302)
Workstation: SAKEC-CYBER-PC11
"""
import unittest
from loan_eligibility import check_loan_eligibility


class TestLoanCoverage(unittest.TestCase):
    def test_tc01_underage_applicant(self):
        # Branch 1 (age < 21 -> True)
        self.assertEqual(check_loan_eligibility(19, 45000, 720), "Rejected - Underage")

    def test_tc02_insufficient_income(self):
        # Branch 1 (False) -> Branch 2 (income < 30000 -> True)
        self.assertEqual(check_loan_eligibility(25, 22000, 720), "Rejected - Insufficient Income")

    def test_tc03_premium_rate_approval(self):
        # Outer else -> Branch 3 (credit_score >= 750 -> True)
        self.assertEqual(check_loan_eligibility(30, 60000, 780), "Approved - Premium Rate")

    def test_tc04_standard_rate_approval(self):
        # Branch 3 (False) -> Branch 4 (credit_score >= 650 -> True)
        self.assertEqual(check_loan_eligibility(28, 45000, 680), "Approved - Standard Rate")

    def test_tc05_low_credit_score(self):
        # Branch 4 (False) -> Inner else
        self.assertEqual(check_loan_eligibility(35, 50000, 580), "Rejected - Low Credit Score")

    def test_tc06_boundary_thresholds(self):
        # Exact boundary checks for age=21, income=30000, score=750 & 650
        self.assertEqual(check_loan_eligibility(21, 30000, 750), "Approved - Premium Rate")
        self.assertEqual(check_loan_eligibility(21, 30000, 650), "Approved - Standard Rate")


if __name__ == "__main__":
    unittest.main(verbosity=2)