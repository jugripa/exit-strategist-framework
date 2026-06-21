# Negotiation and Deal-Structuring Support Module

## Objective
Provide the user with various deal structure scenarios (pure sale, seller financing, equity retention) based on their desire for ongoing control vs a clean exit.

## Input Parameters
- `desires_clean_exit`: Boolean (Does the owner want to leave the industry entirely right now?).
- `needs_cash_upfront`: Boolean (Does the owner urgently need high liquidity on closing day?).
- `cares_about_brand_legacy`: Boolean (Does the owner care deeply about what happens to the menu, name, and staff?).
- `classification`: The opportunity type (e.g., Turnaround, Asset Sale, Growth).

## Processing Steps (Orchestration Logic)
1. **Analyze Deal Structures Based on Inputs**:
   - **Structure A: 100% Cash at Close (Clean Break)**
     - Best if `desires_clean_exit` and `needs_cash_upfront` are true.
     - *Pros*: Immediate liquidity, zero future operational risk.
     - *Cons*: Usually yields the lowest total valuation (buyers discount for risk).
   - **Structure B: Seller Notes / Seller Financing**
     - Best if `desires_clean_exit` is true, but `needs_cash_upfront` is false.
     - *Pros*: Often yields a 10-20% higher ultimate purchase price; acts as an annuity.
     - *Cons*: Risk of default if the new operator fails.
   - **Structure C: Equity Retention & Earn-Out (The Norms Model)**
     - Best if `cares_about_brand_legacy` is true and `desires_clean_exit` is false.
     - *Pros*: Founder stays on board or board-level, participates in future upside of the turnaround or growth. Protects staff and legacy.
     - *Cons*: Lower immediate liquidity. Requires aligning with institutional capital.

2. **Generate Term-Sheet Points (The Ask Checklist)**:
   - Identify the non-negotiables for the attorney: Transition Services Agreement (how long the owner stays to train), IP Transfer (who owns recipes/name), Non-Compete radius, and Lease Assignment liability release.

## Execution
Run `execution/07_deal_structuring.py` with the user inputs to generate the strategic deal recommendation.

## Output
A JSON report outlining the Recommended Structure, its Pros/Cons, Alternative Structures, and the Legal Review Term-Sheet pointers.
