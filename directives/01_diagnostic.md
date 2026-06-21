# Diagnostic and Positioning Module

## Objective
Classify the restaurant sale opportunity (e.g., asset sale, turnaround, growth investment) and establish a core narrative to present to buyers.

## Input Parameters
The agent should expect the following inputs provided by the user or upstream systems:
- `concept_description`: A brief description of the restaurant concept and brand.
- `years_in_operation`: How long the restaurant has been open.
- `current_revenue`: Annual revenue figures.
- `profitability_status`: Current profit margins or status (struggling, profitable, losing money).
- `key_community_metrics`: E.g., social media following, local press, customer reviews.
- `primary_struggle`: What is holding the business back (e.g., debt, archaic systems, lease issues).

## Processing Steps (Orchestration Logic)
1. **Analyze Financial Health vs Brand Strength**:
   - Compare `profitability_status` against `key_community_metrics`.
   - If profitability is low but community metrics are high (and `years_in_operation` > 5), this strongly signals a "Turnaround with Upside" opportunity.
   - If neither financials nor brand are strong, lean toward an "Asset Sale".
   
2. **Determine Opportunity Classification**:
   - **Asset Sale**: Buyer is mostly buying equipment, lease, and location. Brand value is low.
   - **Turnaround**: Business has good bones (strong brand/community) but needs capital and professional management (e.g., Norms Restaurants case study).
   - **Growth Investment**: Business is profitable and looking for capital to expand to new locations.

3. **Develop Core Narrative**:
   - Based on the classification, draft a 2-3 sentence narrative.
   - *Example Turnaround Narrative*: "This is a beloved community institution with proven product-market fit that requires capital and professionalized operations to reach its full profitability potential, rather than a speculative new concept."

## Execution
Run `execution/01_diagnostic.py` passing the input parameters to generate a formatted Diagnostic Report.

## Output
A JSON or Markdown report containing:
- `Classification`: The chosen category.
- `Rationale`: Brief explanation based on inputs.
- `Recommended Narrative`: The crafted story for buyers.
