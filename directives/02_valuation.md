# Valuation and Scenario Module

## Objective
Normalize the restaurant's financials (SDE/EBITDA) and generate realistic pricing scenarios using Income, Market, and Asset approaches.

## Input Parameters
- `annual_revenue`: Total yearly sales.
- `annual_profit`: Net income before adjustments.
- `owner_salary`: Salary currently paid to the owner-operator.
- `discretionary_expenses`: Personal expenses, one-time costs, or above-market lease payments to self.
- `asset_value`: Estimated value of physical equipment and buildout.
- `classification`: The opportunity type determined by the Diagnostic module (e.g., Turnaround, Asset Sale, Growth).

## Processing Steps (Orchestration Logic)
1. **Calculate Normalized Earnings (SDE / EBITDA)**
   - **SDE** (Seller's Discretionary Earnings) = `annual_profit` + `owner_salary` + `discretionary_expenses`.
   - *Note*: SDE is the standard for owner-operated restaurants. EBITDA is used for larger, management-run groups where owner salary is replaced by a GM salary.

2. **Apply Valuation Multiples (Income Approach)**
   - **Revenue Multiple**: Typically 0.25x to 0.40x `annual_revenue` (Corbett suggests ~25-40%).
   - **SDE Multiple**: Typically 1.5x to 2.5x `SDE`. (BizWorth range: 1.3x - 2.6x).
   - Higher multiples apply to "Growth Investments." Lower multiples apply to "Turnarounds."

3. **Calculate Asset-Based Floor**
   - The absolute minimum price is the `asset_value` minus liabilities.

4. **Generate Pricing Scenarios**
   - Provide a Low, Base, and High valuation scenario based on the classification.
   - For an **Asset Sale**, heavily weight the `asset_value`.
   - For a **Turnaround**, use lower-end SDE multiples (e.g., 1.5x).
   - For a **Growth Investment**, use higher-end SDE multiples (e.g., 2.5x).

## Execution
Run `execution/02_valuation.py` passing the inputs to calculate these metrics deterministically.

## Output
A JSON or Markdown report showing:
- Calculated SDE
- Asset Floor Value
- Valuation Scenarios (Low, Base, High)
- Recommended Asking Price Range
