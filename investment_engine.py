from constants import EQUITY_CALC_BASE

def get_allocation(age, risk_preference):
    # Rule of 100 [cite: 28]
    equity_percent = EQUITY_CALC_BASE - age
    
    # Risk Preference logic 
    risk_preference = risk_preference.lower()
    if risk_preference == "high":
        equity_percent = max(equity_percent, 61) # Must be > 60%
    elif risk_preference == "low":
        equity_percent = min(equity_percent, 30)
        
    debt_percent = 100 - equity_percent
    return equity_percent, debt_percent