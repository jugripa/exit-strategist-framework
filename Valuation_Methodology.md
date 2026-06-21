# Exit Strategist: Valuation Methodology

This document outlines the deterministic methodology used by the Exit Strategist AI system (specifically Module 02: `02_valuation.py`) to calculate the valuation scenarios for a restaurant. 

Unlike generic business valuation calculators, this system relies on industry-specific standards for owner-operated restaurants, combining **Income-based approaches** (Seller's Discretionary Earnings), **Asset-based approaches**, and contextual **Classification adjustments** driven by the initial diagnostic module.

---

## 1. Financial Normalization & Multi-Year Averaging

Restaurant financials can be highly volatile year-over-year. The system handles this by allowing multi-year inputs, which it averages to establish a reliable baseline.

The core financial metric used for pricing owner-operated restaurants is **Seller's Discretionary Earnings (SDE)**.

**SDE Calculation Formula:**
```text
SDE = Net Profit + Owner's Salary + Discretionary Expenses
```

* **Net Profit:** The bottom-line income reported on the P&L or tax returns.
* **Owner's Salary:** Compensation explicitly paid to the working owner-operator (W2 wages or guaranteed payments).
* **Discretionary Expenses:** Non-essential business expenses, one-time outlays, or personal benefits run through the business (e.g., personal auto leases, excessive travel, one-time equipment repairs, or above-market rent paid to an owner entity).

*Note on Negative SDE:* If the calculated SDE is zero or negative, the system flags a warning. Income-based approaches are unreliable in this scenario, forcing the system to rely more heavily on the Asset Value floor.

---

## 2. The Asset-Based Floor

For restaurants, physical assets and buildout play a massive role in valuation. A restaurant with poor cash flow but a brand-new kitchen and favorable lease still holds inherent value to an operator.

**Net Asset Value (NAV) Formula:**
```text
Net Asset Value (NAV) = Asset Value - Liabilities
```

* **Asset Value:** Estimated market value of furniture, fixtures, equipment (FF&E), and leasehold improvements.
* **Liabilities:** Any outstanding debts, equipment leases, or loans that the buyer will be assuming as part of the transaction. (Common in Colombian small business transactions where debts are transferred).

The **NAV** acts as the absolute minimum baseline (the "floor") in all valuation scenarios.

---

## 3. The Income-Based Multiples

When valuing healthy, profitable restaurants, buyers look at the cash flow. The system utilizes industry-standard multiples for restaurants (e.g., BizWorth, Corbett ranges):

* **SDE Multiplier Range:** 1.5x to 2.5x
    * *Standard restaurant bounds for SDE multiples fall strictly in this range depending on risk and growth potential.*
* **Revenue Multiplier Range:** 0.25x (25%) to 0.40x (40%)
    * *A secondary sanity-check metric; restaurants generally trade at roughly a third of gross sales.*

---

## 4. Classification-Based Scenario Generation

The final valuation provides three scenarios (**Low**, **Base**, **High**). However, standard static multiples are flawed. The Exit Strategist dynamically adjusts the multiples based on the **Classification** determined in Module 01 (Diagnostic).

### Case A: Asset Sale
*Trigger: High struggle, weak community metrics, low/declining revenue.*

In an Asset Sale, the buyer is purchasing the kitchen and the location without attributing value to the existing brand or cash flow (which is likely negative or negligible).
* **Low Scenario:** `Net Asset Value * 0.8` (Discounted for quick liquidation or distress)
* **Base Scenario:** `Net Asset Value`
* **High Scenario:** `Max(Net Asset Value * 1.2, Average Revenue * 0.2)`
* **Rationale:** Priced heavily on physical assets and location.

### Case B: Growth Investment (and Brand/IP Sale)
*Trigger: Profitable operations, high margins, and/or long tenure with iconic community status.*

Highly profitable, scalable concepts command a premium. Buyers are acquiring a proven system.
* **Low Scenario:** `Max(SDE * 2.0, Average Revenue * 0.3)`
* **Base Scenario:** `Max(SDE * 2.5, Average Revenue * 0.4)`
* **High Scenario:** `Max(SDE * 3.0, Average Revenue * 0.5)`
* **Rationale:** Premium multiples applied due to proven profitability and/or brand equity.

### Case C: Turnaround Investment (or Unclassified)
*Trigger: Struggling financials, but with sufficient revenue scale (>100k) and strong community tenure/brand loyalty.*

These businesses possess brand equity but operational flaws. The valuation blends conservative SDE multiples with the asset floor.
* **Low Scenario:** `Max(SDE * 1.5, Net Asset Value)`
* **Base Scenario:** `Max(SDE * 2.0, Average Revenue * 0.3)`
* **High Scenario:** `Max(SDE * 2.5, Average Revenue * 0.4)`
* **Rationale:** Standard multiples applied, with Net Asset Value acting as a strict price floor to protect the seller from giving away hard assets for free.

---

## Summary

By connecting **Multi-Year Averaging** + **SDE Normalization** + **Contextual Classification Adjustments**, the Exit Strategist produces a valuation that bridges the gap between raw quantitative math and qualitative market realities.
