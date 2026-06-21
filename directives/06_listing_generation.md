# Listing and Marketplace Content Module

## Objective
Draft compelling sales listings in various styles (Confidential, Semi-Confidential, Open) suitable for public marketplaces (e.g., SMERGERS, Business-Asset, BizBuySell) that balance exposure with the need for employee/customer discretion.

## Input Parameters
- `concept_description`: A brief description of the restaurant concept and brand.
- `location`: The neighborhood or city.
- `valuation_ask`: The target asking price or investment amount.
- `key_assets`: (e.g., "fully-equipped 2,000 sq ft kitchen, liquor license, long lease").
- `reason_for_sale`: Why the seller is exiting (e.g., retirement, seeking strategic partner for growth).
- `confidentiality_level`: "High" (blind ad), "Medium" (semi-blind), "Low" (open/transparent).

## Processing Steps (Orchestration Logic)
1. **Determine the Listing Style**:
   - **Highly Confidential ("Blind Ad")**: Do not mention the name, exact location (use county or large region), or specific highly-identifiable menu items. Focus strictly on numbers (Revenue, SDE, Asset values) and general facility specs (e.g., "150-seat casual dining in Metro Area").
   - **Semi-Confidential ("Teaser")**: Can mention the neighborhood or general concept (e.g., "Acclaimed Italian Trattoria in Downtown"). Used to hook buyers before executing an NDA.
   - **Open ("Transparent Sale")**: Used when shutting down quickly or selling purely assets (e.g., "Traspaso de Restaurante [Name] en [Exact Location]").

2. **Draft the Ad Content**:
   - **Headline**: Must be catchy and include the primary draw (High Cash Flow, Prime Location, Turnkey).
   - **Description**: A 2-3 paragraph summary of the concept, the facility/assets, and the opportunity.
   - **Financial Summary Snippet**: Include Asking Price, Gross Revenue (optional), Cash Flow/SDE (optional).
   - **Reason for Sale**: Assure buyers the concept isn't failing irrevocably (unless it's an asset sale). e.g., "Owner seeking partner for next growth phase" or "Owner retiring after 30 years."
   - **Call to Action**: Next steps (e.g., "Contact broker and sign NDA for full prospectus").

## Execution
Run `execution/06_listing_generation.py` passing the inputs to generate the listing drafts.

## Output
A JSON payload containing the Markdown drafts for the listing, tailored to the requested confidentiality level.
