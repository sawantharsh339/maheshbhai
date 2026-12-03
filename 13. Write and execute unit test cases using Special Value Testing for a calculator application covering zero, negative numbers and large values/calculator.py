"""
Experiment 13: Calculator Application for Special Value Testing
Subject: Software Engineering Practices (CSLOR2PC302)
Workstation: SAKEC-CYBER-PC11
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b