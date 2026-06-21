# Investor Targeting and Outreach Module

## Objective
Map potential investor segments (local HNW individuals, hospitality groups, family offices, etc.) and generate targeted outreach campaigns and emails tailored to each group's sophistication and goals.

## Input Parameters
- `concept_name`: The name of the restaurant.
- `classification`: The opportunity type (e.g., Turnaround, Asset Sale, Growth). derived from the Diagnostic module.
- `valuation_ask`: The target asking price or investment amount.
- `deal_structure_preference`: Type of deal desired by the seller (e.g., "Full Sale", "Equity Investment with Retained Management", "Sale with Seller Financing").
- `target_audience`: The preferred investor type if known, otherwise "All".

## Processing Steps (Orchestration Logic)
1. **Identify Ideal Buyer Profiles (IBPs)** based on classification:
   - **Turnaround**: Best suited for *Hospitality Groups* (who have operational expertise) or *Value Investors/Special Situation Funds*. They focus on margins and systems.
   - **Growth**: Best suited for *Family Offices*, *Growth Equity*, or *High-Net-Worth (HNW) Individuals*. They focus on ROI and scaling.
   - **Asset Sale**: Best suited for *First-time Buyers* or *Strategic Buyers* wanting to convert to a new concept.

2. **Define the Value Proposition per Profile**:
   - For HNW/Family Offices: Highlight community impact, passive cash flow, and clear exit strategies (e.g., 5-year buyout or IPO/Sale).
   - For Hospitality Groups/Operators: Highlight the existing infrastructure, location, and operational upside under experienced management.

3. **Draft Outreach Templates**:
   - Generate two variants of an outreach email (Teaser).
   - The email should be concise, professional, and highlight the unique value proposition without giving away strictly confidential details (blind teaser).
   - The email should clearly present the *proposed financial arrangement* (e.g., equity stake vs full buyout) as recommended by Nory pitch-deck standards.

## Execution
Run `execution/04_investor_targeting.py` passing the inputs to generate the buyer profiles and outreach templates.

## Output
A Markdown document containing:
- Recommended Investor Audiences.
- Key Selling Points for each audience.
- Two draft outreach emails (Teasers) tailored to the primary audiences.
