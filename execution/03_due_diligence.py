import json
import argparse

def generate_checklist(concept, has_alcohol, has_lease, has_franchise, years_open, is_colombia=False):
    # Validate inputs
    try:
        import re
        years_match = re.search(r'\d+', str(years_open))
        years_calc = int(years_match.group()) if years_match else 0
    except Exception:
        years_calc = 0
        
    # Base Checklist
    checklist = {
        "1_Financial": [
            "3 Years of Profit and Loss (P&L) Statements",
            "3 Years of Business Tax Returns",
            "Current Balance Sheet",
            "Monthly and Annual Cash Flow Reports",
            "Detailed Breakdown of Discretionary Expenses (SDE Add-backs)"
        ],
        "2_Operations": [
            "Complete Equipment Inventory (Model, Condition, Ownership/Leases)",
            "Staff Roster (Roles, Tenure, Compensation)",
            "Standard Operating Procedures (SOPs) Manual",
            "Vendor Contracts with Renewal Dates",
            "Delivery Platform Reports (Rappi, UberEats, DoorDash, etc.)"
        ],
        "3_Legal_and_Compliance": [
            "Business Licenses and Operating Permits",
            "Recent Health Inspection Reports",
            "Insurance Policies",
            "Litigation History (if applicable)",
            "IP and Trademarks (Recipes, Brand Name Ownership)"
        ],
        "4_Conditional": []
    }

    # Add conditional items based on inputs
    if has_lease:
        checklist["4_Conditional"].append("Lease Agreement (highlighting transfer clauses & assignability)")
        checklist["4_Conditional"].append("Landlord Contact Information")
    else:
        checklist["4_Conditional"].append("Real Estate Appraisal and Title Documents")

    if has_alcohol:
        checklist["4_Conditional"].append("Liquor License Details and Transferability Requirements")
        
    if has_franchise:
        checklist["4_Conditional"].append("Current Franchise Disclosure Document (FDD)")
        checklist["4_Conditional"].append("Franchisor Transfer Agreement and Fees")
        
    if years_calc > 5:
        checklist["4_Conditional"].append("Historical CapEx and Renovation Log")
        
    if is_colombia:
        checklist["3_Legal_and_Compliance"].extend([
            "RUT (Tax ID Document)",
            "Cámara de Comercio (Certificado de Existencia y Representación)",
            "Matrícula Mercantil (Current Year Renewal)",
            "INVIMA / Concepto Sanitario"
        ])

    # Formatting output for tracking
    tracking_output = {}
    total_items = 0
    
    for category, items in checklist.items():
        tracking_output[category] = []
        for item in items:
            total_items += 1
            tracking_output[category].append({
                "Document": item,
                "Status": "Pending",  # User defaults to Pending
                "Priority": "High" if "P&L" in item or "Tax Returns" in item or "Lease" in item else "Medium"
            })
            
    output = {
        "Restaurant": concept,
        "Total_Required_Documents": total_items,
        "Readiness_Score": "0%",
        "Checklist": tracking_output,
        "Warning": "A complete due diligence package inspires buyer confidence and speeds up closing. Do not market until Financials are 100% complete."
    }
    
    import os
    if not os.path.exists('.tmp'):
        os.makedirs('.tmp')
    with open('.tmp/due_diligence_state.json', 'w') as f:
        json.dump(output, f, indent=2)
        
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run Due Diligence Checklist Generator')
    parser.add_argument('--concept', type=str, required=True)
    
    # Parse booleans properly
    def str2bool(v):
        if isinstance(v, bool):
            return v
        if v.lower() in ('yes', 'true', 't', 'y', '1'):
            return True
        elif v.lower() in ('no', 'false', 'f', 'n', '0'):
            return False
        else:
            import argparse
            raise argparse.ArgumentTypeError('Boolean value expected.')
            
    parser.add_argument('--alcohol', type=str2bool, required=True)
    parser.add_argument('--lease', type=str2bool, required=True)
    parser.add_argument('--franchise', type=str2bool, required=True)
    parser.add_argument('--years', type=str, required=True)
    parser.add_argument('--colombia', type=str2bool, default=False, help="Include Colombian legal items")

    args = parser.parse_args()
    
    result = generate_checklist(
        args.concept, 
        args.alcohol, 
        args.lease, 
        args.franchise, 
        args.years,
        args.colombia
    )
    
    print(json.dumps(result, indent=2))
