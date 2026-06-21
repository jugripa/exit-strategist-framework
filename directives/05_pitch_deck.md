# Pitch-Deck Generation Module

## Objective
Auto-generate a structured pitch-deck outline (Information Memorandum/Teaser) that tells a compelling story, highlighting strengths to compensate for any weaknesses (like poor financials), and incorporating turnaround plans and deal terms.

## Input Parameters
- `concept_description`: A brief description of the restaurant concept and brand.
- `classification`: Opportunity type (e.g., Turnaround, Asset Sale, Growth).
- `valuation_ask`: The target asking price or investment amount.
- `key_community_metrics`: E.g., social media following, local press, customer reviews.
- `turnaround_plan`: (Optional) Bullet points on how to fix the current struggles.

## Processing Steps (Orchestration Logic)
1. **Determine Core Narrative Focus**:
   - For a **Turnaround**, the focus is the "Opportunity Slide", highlighting the gap between current mismanagement and the brand's true potential (the "Norms Restaurants" narrative). High emphasis on `key_community_metrics`.
   - For a **Growth** story, the focus is the "Traction & Financials Slide," showing past successes and the roadmap for replication.
   - For an **Asset Sale**, the focus is on the "Location & Infrastructure Slide" (prime real estate, turnkey kitchen).

2. **Generate Standard Presentation Structure**:
   Create a markdown-structured slide outline following best practices (derived from Nory and EatApp):
   - **Slide 1: Title & Concept** (Name, Location, Ask)
   - **Slide 2: Problem/Market Opportunity** (The gap in the market or the unrecognized value of the brand)
   - **Slide 3: Concept & UVP** (Unique Value Proposition)
   - **Slide 4: Traction & Community Moat** (Press, followers, legacy)
   - **Slide 5: Financial Overview** (SDE, revenue trends)
   - **Slide 6: The Strategy / Turnaround Plan** (How capital/management will unlock value)
   - **Slide 7: Use of Funds & Deal Terms** (Equity split, buyout parameters)
   - **Slide 8: Team & Exit Timeline** (Who will run it and when investors get paid)

## Execution
Run `execution/05_pitch_deck.py` passing the inputs to generate the slide-by-slide text content.

## Output
A Markdown document representing the textual content for the pitch deck, ready to be pasted into Slide templates.
