from constants import TAX_FREE_LIMIT, LOW_TAX_LIMIT, HIGH_TAX_LIMIT

def calculate_total_tax(income):
    tax = 0
    if income > HIGH_TAX_LIMIT:
        tax += (income - HIGH_TAX_LIMIT) * 0.30
        income = HIGH_TAX_LIMIT
    if income > LOW_TAX_LIMIT:
        tax += (income - LOW_TAX_LIMIT) * 0.20
        income = LOW_TAX_LIMIT
    if income > TAX_FREE_LIMIT:
        tax += (income - TAX_FREE_LIMIT) * 0.05
    return tax