import json
import argparse
import sys

def run_diagnostic(concept, years, revenue, profit_status, community, struggle):
    """
    Analyzes the inputs to classify the sale type and generate a narrative.
    """
    
    # Simple heuristic logic based on the directive rules
    classification = "Unknown"
    rationale = ""
    narrative = ""

    # Convert and validate inputs
    try:
        # Handle string like "8-10 years" by extracting first digits
        import re
        years_match = re.search(r'\d+', str(years))
        years_int = int(years_match.group()) if years_match else 0
    except Exception:
        years_int = 0

    try:
        rev_clean = str(revenue).lower().replace('$', '').replace(',', '').replace('k', '000').replace('m', '000000')
        revenue_calc = float(re.search(r'[\d\.]+', rev_clean).group()) if re.search(r'[\d\.]+', rev_clean) else 0.0
    except Exception:
        revenue_calc = 0.0

    # Convert to lowercase for easier matching if provided
    profit_status_low = profit_status.lower() if profit_status else ""
    community_low = community.lower() if community else ""
    
    # Turnaround Logic
    if "struggling" in profit_status_low or "low margin" in profit_status_low or "losing" in profit_status_low:
        if ("strong" in community_low or "high" in community_low or "beloved" in community_low or years_int > 5) and revenue_calc > 100000:
            classification = "Turnaround Investment"
            rationale = "Financials indicate struggles, but strong community metrics, tenure, and existing revenue suggest deep brand equity that can be revitalized with operational efficiency."
            narrative = f"{concept} is a beloved community institution with proven product-market fit. It requires capital and professionalized operations to resolve its current {struggle} and reach full profitability, offering investors substantial upside."
        else:
            classification = "Asset Sale"
            rationale = "Financials are poor, revenue is low or declining, and community metrics are weak. Buyers will likely focus on the value of the physical assets and the lease."
            narrative = f"An opportunity to acquire a fully built-out restaurant space and equipment. Ideal for operators looking to bring a new concept to this location."
    
    # Growth / Brand Logic
    elif "profitable" in profit_status_low or "high" in profit_status_low:
        if revenue_calc > 300000 and years_int > 7 and ("known" in community_low or "iconic" in community_low or "beloved" in community_low or "popular" in community_low):
            classification = "Brand/IP Sale"
            rationale = "Mature, profitable brand with strong community recognition. The optimal exit is licensing the brand/recipes/IP rather than a full asset transfer."
            narrative = f"{concept} is a recognized culinary brand with deep customer loyalty, proven recipes, and scalable intellectual property. Ideal for multi-unit operators or franchisors looking to license a proven concept."
        else:
            classification = "Growth Investment"
            rationale = "The business is currently profitable, making it an attractive target for scaling."
            narrative = f"{concept} represents a proven, profitable concept ready for expansion. Investors can leverage the existing success to scale to new markets."
        
    else:
         classification = "Unclassified / Need More Data"
         rationale = "The provided inputs do not clearly align with standard sale profiles."
         narrative = "Please provide more detailed financial and community metrics for a precise narrative."

    
    output = {
        "Classification": classification,
        "Rationale": rationale,
        "Recommended Narrative": narrative
    }
    
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run Restaurant Diagnostic')
    parser.add_argument('--concept', type=str, required=True)
    parser.add_argument('--years', type=str, required=True)
    parser.add_argument('--revenue', type=str, required=True)
    parser.add_argument('--profit_status', type=str, required=True)
    parser.add_argument('--community', type=str, required=True)
    parser.add_argument('--struggle', type=str, required=True)

    args = parser.parse_args()
    
    result = run_diagnostic(args.concept, args.years, args.revenue, args.profit_status, args.community, args.struggle)
    
    print(json.dumps(result, indent=2))
