import json
import argparse

def generate_targeting_strategy(concept, classification, valuation_ask, deal_structure, audience):
    if not concept or not classification or not valuation_ask:
        return {"error": "Missing required inputs."}
    
    profiles = []
    email_templates = {}
    
    class_lower = classification.lower() if classification else ""
    
    # 1. Determine Profiles
    if "turnaround" in class_lower:
        profiles = ["Hospitality Groups (Operational Expertise)", "Value Investors / Restructuring Funds"]
        selling_points = "Established community presence, proven product-market fit, significant margin upside through professionalized operations and cost infrastructure."
        email_focus = "revitalizing an iconic brand with strong bones"
        
    elif "growth" in class_lower:
        profiles = ["Family Offices", "High-Net-Worth Individuals (HNWI)", "Growth Equity"]
        selling_points = "Proven profitability, scalable concept, turnkey operations ready for multi-unit expansion."
        email_focus = "partnering to scale a highly profitable, proven concept"
        
    else: # Asset Sale or default
        profiles = ["First-time Buyers", "Strategic Buyers (Competitors/New Concepts)"]
        selling_points = "Prime real estate/lease, fully built-out kitchen infrastructure, immediate market entry without build-out delays."
        email_focus = "a turnkey facility in a prime location ready for modern operations"
        
    if audience != "All" and audience not in profiles:
        profiles.insert(0, audience) # Prioritize user specified audience

    # 2. Generate Email Templates
    # Template 1: Financial & ROI Focus (For institutional/experienced investors)
    email_templates["Template_1_Financial_Focus"] = f"""
Subject: Confidential Restaurant Investment Opportunity: {classification} in Prime Market

Hello [Name],

I am reaching out to share a confidential investment opportunity regarding {concept}, a highly-rated restaurant concept. We are currently classifying this as a {classification} opportunity.

The business offers {selling_points}. We are seeking an energetic partner or buyer for a {deal_structure} at approximately ${valuation_ask} valuation. 

Our proposed arrangement focuses on {email_focus}, offering an attractive return horizon. 

If this aligns with your current investment thesis, I would be happy to send over the initial summary (Teaser) and arrange a brief introductory call.

Best regards,
[Your Name/Broker Name]
"""

    # Template 2: Brand & Lifestyle Focus (For HNW, local investors, family offices)
    email_templates["Template_2_Brand_Focus"] = f"""
Subject: Exclusive Opportunity: Partnering with a Beloved Local Dining Institution

Dear [Name],

I'm contacting you because of your strong track record of investing in community-focused businesses. We are currently representing {concept}, a well-established dining destination.

This is a unique {deal_structure} opportunity. The brand possesses deep community ties and {selling_points}. We are inviting select investors to discuss entering at a ${valuation_ask} valuation basis. 

The strategy over the next 3-5 years focuses heavily on {email_focus}. 

Please let me know if you would like to sign an NDA to receive the full prospectus and financials.

Warmly,
[Your Name/Broker Name]
"""

    # Template 3: Spanish Version (For Latin American Investors)
    email_templates["Template_3_Spanish_Brand_Focus"] = f"""
Asunto: Oportunidad Exclusiva: Inversión en un Concepto Gastronómico Reconocido

Estimado/a [Nombre],

Me pongo en contacto con usted debido a su historial de inversiones en negocios con fuerte impacto local. Actualmente representamos a {concept}, un destino gastronómico bien establecido.

Esta es una oportunidad única de {deal_structure}. La marca posee fuertes lazos con la comunidad y {selling_points}. Estamos invitando a un grupo selecto de inversores a conversar sobre una entrada con una valoración base de ${valuation_ask}.

La estrategia para los próximos 3-5 años se centra en {email_focus}.

Por favor avíseme si le gustaría firmar un Acuerdo de Confidencialidad (NDA) para recibir el prospecto completo y los estados financieros.

Atentamente,
[Su Nombre/Nombre del Broker]
"""


    output = {
        "Concept": concept,
        "Target_Profiles": profiles,
        "Key_Selling_Points": selling_points,
        "Outreach_Emails": email_templates
    }
    
    return output

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Run Investor Targeting Generator')
    parser.add_argument('--concept', type=str, required=True)
    parser.add_argument('--classification', type=str, required=True)
    parser.add_argument('--valuation_ask', type=str, required=True)
    parser.add_argument('--deal_structure', type=str, required=True)
    parser.add_argument('--audience', type=str, default="All")

    args = parser.parse_args()
    
    result = generate_targeting_strategy(
        args.concept, 
        args.classification, 
        args.valuation_ask, 
        args.deal_structure, 
        args.audience
    )
    
    print(json.dumps(result, indent=2))
