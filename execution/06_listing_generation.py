import json
import argparse

def generate_listing(concept, location, valuation_ask, key_assets, reason_for_sale, confidentiality, classification):
    if not concept or not location or not valuation_ask:
        return {"error": "Missing required inputs for listing generation."}

    confid_lower = confidentiality.lower() if confidentiality else "medium"
    class_lower = classification.lower() if classification else "standard"
    
    if "high" in confid_lower:
        if "turnaround" in class_lower or "asset" in class_lower:
            headline = f"Prime Turnkey Restaurant Facility in Retail Trade Area"
            description = f"CONFIDENTIAL SALE. A fully equipped dining space located in a high-traffic regional hub. The state-of-the-art facility includes {key_assets}. Name and exact location will only be disclosed upon execution of a Non-Disclosure Agreement (NDA)."
        else:
            headline = f"Highly Profitable Turnkey Restaurant/Facility in Prime Retail Trade Area"
            description = f"CONFIDENTIAL SALE. A highly successful dining concept located in a high-traffic regional hub is seeking a new owner/partner. The state-of-the-art facility includes {key_assets}. The operation boasts strong community ties and excellent margins. Name and exact location will only be disclosed upon execution of a Non-Disclosure Agreement (NDA)."
        
    elif "low" in confid_lower or "open" in confid_lower:
        headline = f"For Sale/Traspaso: The Iconic {concept} in {location}"
        description = f"A rare opportunity to acquire {concept}, located right in the heart of {location}. This beloved community staple comes with {key_assets}. {reason_for_sale}. A perfect turnkey opportunity for a seasoned operator to take over immediately and build upon our established legacy."
        
    else: # Medium / Semi-confidential
        headline = f"Established Dining Concept & Turnkey Facility in the {location} Area"
        description = f"An exceptional opportunity to acquire a well-known culinary destination in the {location} market. Ownership has invested heavily to build out {key_assets}. {reason_for_sale}. This conceptually strong operation is an ideal turnaround or growth play for hospitality groups looking to expand footprint quickly. Full financials and brand details available with NDA."

    listing_md = f"""
# {headline}

**Asking Price:** ${valuation_ask}

{description}

**Reason for Sale:** {reason_for_sale}

**Next Steps:** Please reply to this listing to request the standard NDA. Do not speak with employees regarding the sale.
"""

    output = {
        "Confidentiality_Level": confidentiality,
        "Listing_Markdown": listing_md
    }
    
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run Marketplace Listing Generator')
    parser.add_argument('--concept', type=str, required=True)
    parser.add_argument('--location', type=str, required=True)
    parser.add_argument('--valuation_ask', type=str, required=True)
    parser.add_argument('--key_assets', type=str, required=True)
    parser.add_argument('--reason_for_sale', type=str, required=True)
    parser.add_argument('--confidentiality', type=str, default="Medium")
    parser.add_argument('--classification', type=str, default="Unknown", help="Classification (e.g., Turnaround, Growth)")

    args = parser.parse_args()
    
    result = generate_listing(
        args.concept, 
        args.location, 
        args.valuation_ask, 
        args.key_assets, 
        args.reason_for_sale, 
        args.confidentiality,
        args.classification
    )
    
    print(json.dumps(result, indent=2))
