import json
import argparse

def generate_deal_structure(clean_exit, cash_upfront, cares_legacy, classification):
    
    recommended_structure = ""
    pros = []
    cons = []
    
    if not classification:
        return {"error": "Missing required classification input."}

    class_lower = classification.lower()

    if clean_exit and cash_upfront:
        recommended_structure = "100% Cash Purchase (The Clean Break)"
        pros = ["Immediate liquidity", "Zero operational or default risk post-closing", "Clean mental break from the industry"]
        cons = ["Yields the lowest total valuation vs other methods", "Buyer assumes 100% of risk, so they will push hard on due diligence concessions", "Loss of all control over brand legacy"]
        if "turnaround" in class_lower:
            cons.append("Turnaround buyers will demand extreme discounts for cash-only purchases.")
        alternative = "Structured Earn-Out or Phased Buyout"

    elif clean_exit and not cash_upfront:
        if "asset" in class_lower:
            recommended_structure = "Sale with Seller Financing (Asset Sale Risk)"
            pros = ["Allows you to sell the assets faster to a buyer unable to get traditional loans."]
            cons = ["If new owner fails, you may have to reclaim used/depreciated equipment.", "Capital tied up in business you no longer control."]
        else:
            recommended_structure = "Sale with Seller Financing (Seller Note)"
            pros = ["Typically results in a 10-20% higher overall sale price", "Provides monthly annuity income with interest", "Attracts a much larger pool of buyers who cannot get traditional SBA loans"]
            cons = ["Risk of default if the new operator mismanages the business", "Your capital is tied up in a business you no longer control"]
        alternative = "100% Cash Purchase (The Clean Break) - Only if you accept a lower final price."

    elif not clean_exit and cares_legacy:
        if "growth" in class_lower:
            recommended_structure = "Minority Sale with Major Equity Retention (Growth Partner)"
            pros = ["Highly lucrative. Partner brings capital for expansion while you retain significant upside.", "Protects brand legacy."]
        else:
            recommended_structure = "Majority Sale with Equity Retention (The Partnership Play)"
            pros = ["Capitalizes on the current 'Turnaround'/'Growth' potential alongside professional investors", "Protects the brand legacy and long-tenured staff", "Significant second 'bite of the apple' when the partner eventually exits"]
        cons = ["Requires working under institutional or new ownership rules", "Lower immediate liquidity", "Potential culture clashes with the new operating partner"]
        alternative = "Structured Earn-Out or Phased Buyout"
        
    else:
        recommended_structure = "Structured Earn-Out or Phased Buyout"
        pros = ["Bridges valuation gaps between seller ask and buyer offer", "Seller is rewarded for hitting transition targets"]
        cons = ["Complex legal structuring", "Metrics can be manipulated by the new owner to avoid paying the earn-out"]
        alternative = "Sale with Seller Financing (Seller Note)"

    # Term Sheet Checklist
    term_sheet_checklist = [
        "Transition Services Agreement (Define duration, e.g., 30 days unpaid, 90 days paid consulting)",
        "Lease Assignment & Liability (Ensure seller's personal guarantees are fully released by the landlord)",
        "Intellectual Property Transfer (Explicitly define ownership of recipes, trademarks, and social media handles)",
        "Non-Compete Boundaries (Define reasonable geographic radius and duration, e.g., 5 miles for 3 years)",
        "Staff Retention Assurances (If legacy is a concern, mandate minimum employment periods for key staff)"
    ]

    output = {
        "Recommended_Deal_Structure": recommended_structure,
        "Pros": pros,
        "Cons": cons,
        "Alternative_Structure": alternative,
        "Term_Sheet_Focus_Areas": term_sheet_checklist,
        "Disclaimer": "This is strategic advice generated for negotiation framing. An M&A attorney must review all Binding Term Sheets and Asset Purchase Agreements."
    }
    
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run Deal Structuring')
    
    def str2bool(v):
        if isinstance(v, bool):
            return v
        if v.lower() in ('yes', 'true', 't', 'y', '1'):
            return True
        elif v.lower() in ('no', 'false', 'f', 'n', '0'):
            return False
        else:
            raise argparse.ArgumentTypeError('Boolean value expected.')
            
    parser.add_argument('--clean_exit', type=str2bool, required=True)
    parser.add_argument('--cash_upfront', type=str2bool, required=True)
    parser.add_argument('--cares_legacy', type=str2bool, required=True)
    parser.add_argument('--classification', type=str, required=True)

    args = parser.parse_args()
    
    result = generate_deal_structure(
        args.clean_exit, 
        args.cash_upfront, 
        args.cares_legacy, 
        args.classification
    )
    
    print(json.dumps(result, indent=2))
