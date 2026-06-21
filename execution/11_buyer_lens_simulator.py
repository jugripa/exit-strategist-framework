import json
import argparse
import re

def simulate_buyer_objections(concept, classification, sde, revenue, asset_value, asking_price, years_open):
    if not concept or not asking_price:
        return {"error": "Missing required inputs: concept and asking_price are required."}

    try:
        sde = float(sde)
        revenue = float(revenue)
        asset_value = float(asset_value)
        asking_price = float(asking_price)
        # Fuzzy int parsing for years - consistent with 01_diagnostic.py
        years_match = re.search(r'\d+', str(years_open))
        years = int(years_match.group()) if years_match else 0
    except Exception:
        return {"error": "Financial inputs must be numeric."}

    class_lower = (classification or "").lower()
    pairs = []

    # --- SDE Objections ---
    if sde <= 0:
        pairs.append({
            "Objection": f"Your SDE is negative (${sde:,.0f}). I'm not buying a job — I'm buying an income stream. I'll only offer what the equipment is worth.",
            "Rebuttal": "Counter: Acknowledge the negative SDE, but emphasize the turnaround lever — e.g., labor cost reduction, renegotiated vendor contracts, or a menu refresh. Show projected SDE post-optimization."
        })
    elif sde / asking_price < 0.20:
        pairs.append({
            "Objection": f"Your asking price implies a payback period of over 5 years. Industry standard for restaurants is 2-3x SDE. I'd need a significant price reduction.",
            "Rebuttal": "Counter: Justify the premium with recurring revenue, brand loyalty, a strong lease, or intangible goodwill. Alternatively, offer seller financing to bridge the gap."
        })

    # --- Revenue Objections ---
    if revenue < 200000:
        pairs.append({
            "Objection": f"Annual revenue of ${revenue:,.0f} is very small. Fixed overhead will eat into margins immediately. This is a micro-business risk.",
            "Rebuttal": "Counter: Highlight the low overhead model, the loyal customer base paying premium prices, and comparison to local comps."
        })

    # --- Price-to-Asset Ratio ---
    price_to_assets = asking_price / asset_value if asset_value > 0 else 0
    if price_to_assets > 2.5:
        pairs.append({
            "Objection": f"Your asking price is {price_to_assets:.1f}x the asset value. If the business underperforms, my downside is significant.",
            "Rebuttal": "Counter: Emphasize goodwill, brand equity, and proprietary recipes or processes that justify the premium above tangible asset value."
        })

    # --- Classification-Specific Objections ---
    if "turnaround" in class_lower:
        pairs.append({
            "Objection": "If this is a turnaround play, I'm taking on all the operational risk of fixing a broken business. Why didn't you fix it yourself?",
            "Rebuttal": "Counter: Be transparent about the specific operational issue (e.g., owner burnout, wrong market segment). Show the specific fix and its estimated cost. Offer a transition period to de-risk the handoff."
        })
    elif "asset" in class_lower:
        pairs.append({
            "Objection": "For an asset sale, I only want the lease and the kitchen. I'll negotiate hard — I don't need your brand, staff, or recipes.",
            "Rebuttal": "Counter: Bundle the assets strategically. Offer a 30-day operational handoff to transfer supplier relationships and recipe know-how, adding value beyond the physical assets."
        })
    elif "brand" in class_lower or "ip" in class_lower:
        pairs.append({
            "Objection": "What is the formal trademark status of the brand name and recipes? Are they registered? I need a clean chain of title before any IP deal.",
            "Rebuttal": "Counter: Provide existing IP registrations or commit to formalizing them as a pre-closing condition. Engage an IP attorney to deliver a clean title opinion."
        })
        pairs.append({
            "Objection": "What prevents you (or former employees) from opening a similar concept after sale? The non-compete terms need to be iron-clad.",
            "Rebuttal": "Counter: Offer a comprehensive non-compete clause covering: your name, concept name, key recipes, and a defined geographic radius and duration (e.g., 50km, 5 years)."
        })

    # --- Tenure Objections ---
    if years < 3:
        pairs.append({
            "Objection": f"The business has only been open {years} year(s). It hasn't proven long-term viability across economic cycles.",
            "Rebuttal": "Counter: Show strong month-over-month growth trends or a signed long-term lease to demonstrate stability commitments."
        })

    if not pairs:
        pairs.append({
            "Objection": "The financials look reasonable. Primary negotiation will focus on deal structure (cash vs. seller note) and the transition timeline.",
            "Rebuttal": "Focus on maximizing deal structure: push for 70/30 cash/seller note with a favorable interest rate."
        })

    output = {
        "Concept": concept,
        "Classification": classification,
        "Negotiation_Prep": pairs,
        "Disclaimer": "This is a simulation tool to help sellers prepare for negotiations. It does not reflect a real buyer's opinion."
    }

    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simulate Buyer Objections for M&A Negotiations")
    parser.add_argument('--concept', type=str, required=True)
    parser.add_argument('--classification', type=str, required=True)
    parser.add_argument('--sde', type=float, required=True)
    parser.add_argument('--revenue', type=float, required=True)
    parser.add_argument('--asset_value', type=float, required=True)
    parser.add_argument('--asking_price', type=float, required=True)
    parser.add_argument('--years_open', type=str, required=True, help="Years open (accepts '8' or '8-10 years')")

    args = parser.parse_args()

    result = simulate_buyer_objections(
        args.concept,
        args.classification,
        args.sde,
        args.revenue,
        args.asset_value,
        args.asking_price,
        args.years_open
    )

    print(json.dumps(result, indent=2))
