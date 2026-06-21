import json
import argparse

def calculate_valuation(revenue_history, profit_history, owner_salary, discretionary, asset_value, liabilities, classification, currency="USD"):
    # Validate and average histories
    try:
        def average_financials(val):
            if isinstance(val, (int, float)):
                return float(val)
            vals = [float(v.strip()) for v in str(val).split(',')]
            return sum(vals) / len(vals) if vals else 0.0
            
        revenue = average_financials(revenue_history)
        profit = average_financials(profit_history)
        owner_salary = average_financials(owner_salary)
        discretionary = average_financials(discretionary)
        asset_value = float(asset_value)
        liabilities = float(liabilities)
    except Exception:
        return {"error": "Financial inputs must be numeric or comma-separated numbers for multi-year averaging."}

    # Asset floor adjusts for liabilities
    net_asset_value = asset_value - liabilities

    # 1. Calculate Normalized Earnings (SDE)
    sde = profit + owner_salary + discretionary
    
    warning = ""
    if sde <= 0:
        warning = "Warning: Calculated SDE is zero or negative. Income-based valuation approaches are unreliable. Focus primarily on Asset Value."

    
    # Base Multiples
    revenue_multiple_low = 0.25
    revenue_multiple_high = 0.40
    sde_multiple_low = 1.5
    sde_multiple_high = 2.5
    
    # 2. Adjust multiples based on classification
    class_lower = classification.lower() if classification else ""
    
    if "asset" in class_lower:
        # Asset sales are mostly priced on net assets, ignore income multiples if SDE is negative or low
        low_val = net_asset_value * 0.8
        base_val = net_asset_value
        high_val = max(net_asset_value * 1.2, revenue * 0.2)
        rationale = "Priced heavily on physical assets and location due to 'Asset Sale' classification."
        
    elif "growth" in class_lower:
        # Growth investments get a premium
        low_val = max(sde * 2.0, revenue * 0.3)
        base_val = max(sde * 2.5, revenue * 0.4)
        high_val = max(sde * 3.0, revenue * 0.5)
        rationale = "Premium multiples applied due to 'Growth Investment' classification and proven profitability."
        
    else:
        # Turnaround / Variable
        # Blend of SDE and Revenue
        low_val = max(sde * sde_multiple_low, net_asset_value)
        base_val = max(sde * 2.0, revenue * 0.3)
        high_val = max(sde * sde_multiple_high, revenue * 0.4)
        rationale = "Standard SDE and Revenue multiples applied, with net asset value acting as a price floor."

    # Format output
    output = {
        "Currency": currency,
        "Financials": {
            "Averaged_Revenue": revenue,
            "Averaged_Profit": profit,
            "Averaged_Owner_Salary": owner_salary,
            "Averaged_Discretionary": discretionary,
            "Calculated_SDE": sde
        },
        "Asset_Floor": net_asset_value,
        "Scenarios": {
            "Low": round(low_val, 2),
            "Base": round(base_val, 2),
            "High": round(high_val, 2)
        },
        "Pricing_Rationale": rationale
    }
    
    if warning:
        output["Warning"] = warning
        
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run Restaurant Valuation')
    parser.add_argument('--revenue', type=str, required=True, help="Comma-separated list (e.g. 500000,550000)")
    parser.add_argument('--profit', type=str, required=True, help="Comma-separated list")
    parser.add_argument('--owner_salary', type=str, required=True)
    parser.add_argument('--discretionary', type=str, required=True)
    parser.add_argument('--asset_value', type=float, required=True)
    parser.add_argument('--liabilities', type=float, default=0.0)
    parser.add_argument('--classification', type=str, required=True)
    parser.add_argument('--currency', type=str, default="USD")

    args = parser.parse_args()
    
    result = calculate_valuation(
        args.revenue, 
        args.profit, 
        args.owner_salary, 
        args.discretionary, 
        args.asset_value, 
        args.liabilities,
        args.classification,
        args.currency
    )
    
    print(json.dumps(result, indent=2))
