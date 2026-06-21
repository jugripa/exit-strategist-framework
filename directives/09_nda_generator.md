# NDA Generator Module

## Objective
Generate a professional, bilingual (English/Spanish) Mutual Non-Disclosure Agreement (NDA) for use in restaurant M&A transactions. The NDA is triggered when a buyer has expressed interest and requested more information from an outreach email.

## Inputs
- `seller_name` (str): Full legal name of the seller/disclosing party.
- `restaurant_name` (str): Name of the restaurant being sold.
- `buyer_name` (str): Full legal name of the prospective buyer/receiving party (can be placeholder).
- `city` (str): City/jurisdiction where the NDA is executed.
- `colombia` (bool): If `true`, generates a bilingual document with a Spanish version and Colombian-law governing clause. Default: `false`.

## Processing Steps
1. **Populate Template**: Fill the NDA template with the provided inputs.
2. **Localize Language**: If `colombia=true`, append the Spanish NDA block after the English version and replace governing law with Colombian jurisdiction.
3. **Output**: Return a Markdown-formatted NDA document ready to be sent or printed.

## Execution
Run `execution/09_nda_generator.py` with the required inputs.

## Output
A JSON object containing a `NDA_Markdown` field with the complete, formatted NDA text.
