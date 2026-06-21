# Due-Diligence / Data-Room Module

## Objective
Generate and track a tailored checklist of required due-diligence documents (Data Room) to prepare the restaurant for sale, ensuring buyers and their attorneys have all necessary information.

## Input Parameters
- `concept_description`: A brief description of the restaurant concept and brand.
- `has_alcohol`: Boolean indicating if the restaurant serves alcohol.
- `has_lease`: Boolean indicating if the restaurant leases its space (vs owning real estate).
- `has_franchise`: Boolean indicating if it's a franchise location.
- `years_in_operation`: How long the restaurant has been open.

## Processing Steps (Orchestration Logic)
1. **Compile Core Financials**:
   - Every sale requires: 3 years of Profit & Loss statements, 3 years of Tax Returns, Balance Sheets, and a breakdown of discretionary expenses (owner add-backs).

2. **Compile Core Operations & Legal**:
   - Every sale requires: Equipment Inventory (model, condition, ownership), Staff Roster (roles, compensation), Vendor Contracts, Health Inspections, SOP manuals (recipes, training).

3. **Incorporate Conditional Requirements**:
   - If `has_lease` is true: Add "Lease agreement with transfer clauses/assignability specs".
   - If `has_alcohol` is true: Add "Liquor License Details and Transferability requirements".
   - If `has_franchise` is true: Add "Franchise Disclosure Document (FDD)" and "Franchisor Transfer Agreement".
   - If `years_in_operation` > 5: Add "Historical CapEx/Renovation Log".

4. **Calculate Completion Score**:
   - The user will mark items as "Available", "Pending", or "Missing".
   - Calculate a Data-Room Readiness Percentage based on Available items.

## Execution
Run `execution/03_due_diligence.py` passing the inputs to generate the structured checklist. 

## Output
A JSON checklist defining the exact documents required, categorized by section (Financial, Operations, Legal, Conditional), and formatted for a checklist UI or tracking sheet.
