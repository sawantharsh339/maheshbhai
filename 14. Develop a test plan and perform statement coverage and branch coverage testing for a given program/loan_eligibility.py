"""
Experiment 14: Loan Eligibility Module for Statement & Branch Coverage Testing
Subject: Software Engineering Practices (CSLOR2PC302)
Workstation: SAKEC-CYBER-PC11
"""


def check_loan_eligibility(age, income, credit_score):
    """Evaluates loan application across 4 conditional branches (8 branch edges)."""
    if age < 21:
        return "Rejected - Underage"
    elif income < 30000:
        return "Rejected - Insufficient Income"
    else:
        if credit_score >= 750:
            return "Approved - Premium Rate"
        elif credit_score >= 650:
            return "Approved - Standard Rate"
        else:
            return "Rejected - Low Credit Score"