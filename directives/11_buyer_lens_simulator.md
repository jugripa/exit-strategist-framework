# Buyer Lens Simulator Module

## Objective
Act as a "red team" to simulate how a skeptical, experienced buyer would react to the restaurant's financial and operational profile. Gives the seller a realistic preview of objections before entering negotiations, along with suggested rebuttals for each challenge.

## Trigger Conditions
- **Run after:** Module 02 (Valuation) — requires `sde`, `revenue`, and `asking_price` from the Valuation output.
- **Run before:** Module 07 (Deal Structuring) — simulation results should inform the seller's opening position.

## Inputs
- `concept` (str): Name of the restaurant.
- `classification` (str): Output from Module 01 Diagnostic (e.g., "Turnaround Investment", "Growth Investment", "Asset Sale", "Brand/IP Sale").
- `sde` (float): Seller's Discretionary Earnings from Module 02.
- `revenue` (float): Annual revenue from Module 02.
- `asset_value` (float): Total asset value from Module 02.
- `asking_price` (float): The seller's target asking price.
- `years_open` (int or str): Years the restaurant has been in operation (accepts strings like "8-10 years").

## Processing Steps
1. **Financial Stress Tests**: Check SDE negativity, SDE-to-price ratio, and revenue scale to surface income-based objections.
2. **Price-to-Asset Ratio**: Flag if asking price is more than 2.5x the asset value.
3. **Classification-Specific Objections**: Apply classification-aware objection templates (e.g., Brand/IP buyers ask about trademark chain of title; Turnaround buyers ask why the owner didn't fix it themselves).
4. **Tenure Check**: Flag businesses under 3 years as high-risk for viability objections.
5. **Pair Output**: Return each objection paired with a matching seller rebuttal in a structured list.

## Execution
Run `execution/11_buyer_lens_simulator.py` after completing Module 02 Valuation.

## Output
A JSON object containing:
- `Concept`: Restaurant name
- `Classification`: Sale type
- `Negotiation_Prep`: A list of `{"Objection": "...", "Rebuttal": "..."}` pairs
- `Disclaimer`: Legal/advisory disclaimer
