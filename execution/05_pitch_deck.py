import json
import argparse

def generate_pitch_deck(concept, classification, valuation_ask, community_metrics, turnaround_plan, revenue="[Insert Revenue]", sde="[Insert SDE]", concept_description="", market_context="", team_bio="", capital_allocation=""):
    if not concept or not classification or not valuation_ask:
        return {"error": "Missing required inputs for Pitch Deck generation."}
    
    class_lower = classification.lower() if classification else ""
    
    # Narrative Focusing
    if "turnaround" in class_lower:
        story_hook = "A beloved community institution ready to reach its full profitable potential through professional operational management."
        slide_6_title = "The Turnaround Strategy"
        slide_6_content = turnaround_plan if turnaround_plan else "Implementation of rigorous cost controls, updated SOPs, and marketing revitalization."
    elif "growth" in class_lower:
        story_hook = "A highly profitable, scalable dining concept poised for multi-unit expansion."
        slide_6_title = "The Expansion Strategy"
        slide_6_content = turnaround_plan if turnaround_plan else "Targeting 3 new locations in adjacent high-density demographics over the next 24 months."
    elif "brand" in class_lower or "ip" in class_lower:
        story_hook = "A recognized culinary brand with strong IP (recipes, trademarks, and customer loyalty) ready to be licensed or acquired."
        slide_6_title = "Brand & IP Monetization"
        slide_6_content = turnaround_plan if turnaround_plan else "Licensing the brand concept, proprietary recipes, and customer data to expand into new markets without full operations."
    else:
        story_hook = "A turnkey, fully-equipped restaurant space in a prime location."
        slide_6_title = "Infrastructure Advantage"
        slide_6_content = turnaround_plan if turnaround_plan else "Immediate market entry with zero build-out delays or permitting risks."

    # Deck Generation
    deck = []
    
    deck.append(f"### Slide 1: Title & Overview\n**{concept}**\n*Investment Opportunity: {classification}*\n**Ask:** ${valuation_ask}")
    
    deck.append(f"### Slide 2: The Opportunity\n{story_hook}\nMarket conditions and local demographics highlight a lucrative gap that {concept} is uniquely positioned to fill.")
    
    uvp_text = concept_description if concept_description else f"{concept} offers a distinct dining experience with a loyal customer base and a proven operational model."
    deck.append(f"### Slide 3: Concept & Unique Value Proposition (UVP)\n{uvp_text}")
    
    market_text = market_context if market_context else "[Insert competitive landscape overview: key competitors, market size, and why this concept has a defensible position.]"
    deck.append(f"### Slide 4: Competition & Market\n{market_text}")
    
    deck.append(f"### Slide 5: Traction & The \"Community Moat\"\nOur strongest asset is our customer base.\n**Proof points:** {community_metrics}")
    
    deck.append(f"### Slide 6: Financial Overview\n**Annual Revenue:** {revenue}\n**Seller's Discretionary Earnings (SDE):** {sde}\n\n[Compare current vs. projected optimized margins post-transaction.]")
    
    deck.append(f"### Slide 7: {slide_6_title}\n**The Plan:**\n{slide_6_content}")
    
    alloc_text = capital_allocation if capital_allocation else "[E.g., 30% CapEx Refresh, 40% Working Capital, 30% Debt Restructuring]"
    deck.append(f"### Slide 8: Use of Funds & Deal Structure\n**Investment Required:** ${valuation_ask}\n**Structure:** [E.g., 60% Equity / 40% Seller Note]\n**Capital Allocation:** {alloc_text}")
    
    team_text = team_bio if team_bio else "[Insert Key Operator/Chef background — years of industry experience, relevant past ventures]"
    deck.append(f"### Slide 9: Team & Exit Strategy\n**Management:** {team_text}\n**Exit Timeline:** Targeted 5-year horizon through a management buyout or strategic sale to a hospitality group once AUV (Average Unit Volume) targets are hit.")

    output_md = "\n\n".join(deck)

    output = {
        "Status": "Success",
        "Recommended_Focus": story_hook,
        "Pitch_Deck_Markdown": output_md
    }
    
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run Pitch Deck Generator')
    parser.add_argument('--concept', type=str, required=True)
    parser.add_argument('--classification', type=str, required=True)
    parser.add_argument('--valuation_ask', type=str, required=True)
    parser.add_argument('--community_metrics', type=str, required=True)
    parser.add_argument('--turnaround_plan', type=str, default="")
    parser.add_argument('--revenue', type=str, default="[Insert Revenue]")
    parser.add_argument('--sde', type=str, default="[Insert SDE]")
    parser.add_argument('--concept_description', type=str, default="", help="Full UVP description for Slide 3")
    parser.add_argument('--market_context', type=str, default="", help="Competitive landscape overview for Slide 4")
    parser.add_argument('--team_bio', type=str, default="", help="Key operator/chef background for Slide 9")
    parser.add_argument('--capital_allocation', type=str, default="", help="Capital use breakdown for Slide 8")

    args = parser.parse_args()
    
    result = generate_pitch_deck(
        args.concept, 
        args.classification, 
        args.valuation_ask, 
        args.community_metrics, 
        args.turnaround_plan,
        args.revenue,
        args.sde,
        args.concept_description,
        args.market_context,
        args.team_bio,
        args.capital_allocation
    )
    
    print(json.dumps(result, indent=2))
