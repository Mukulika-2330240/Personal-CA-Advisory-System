from constants import EMERGENCY_FUND_MULTIPLIER, SAVINGS_RATIO

def get_financial_health(monthly_expenses, annual_income):
    # Emergency fund check 
    e_fund_goal = monthly_expenses * EMERGENCY_FUND_MULTIPLIER
    
    # 50/30/20 Rule savings target [cite: 27]
    recommended_savings = annual_income * SAVINGS_RATIO
    
    return e_fund_goal, recommended_savings