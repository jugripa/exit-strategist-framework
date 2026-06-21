# Master Orchestration and Session Management

## Objective
Provide the orchestrating agent with instructions on how to maintain long-term memory via state persistence (`session.json`) and run the modules in the correct sequence.

## Core Logic
- A `session.json` file should be maintained in the `.tmp/` directory to store all user inputs, intermediate outputs, and the current state/phase.
- The session manager ensures that outputs from one module (e.g., classification) are automatically loaded as inputs for downstream modules (e.g., valuation, listing), removing the need for manual copy-pasting or duplicate questioning.
- The `SESSION_FILE` path is configurable via the `SESSION_FILE` environment variable (defaults to `.tmp/session.json`).

## Sequence of Modules
The normal execution flow should follow:
1. **01_diagnostic.py** → Captures base inputs and computes opportunity classification.
2. **02_valuation.py** → Uses classification and financials to value the restaurant, blending live market comps.
3. **03_due_diligence.py** → Creates a data room checklist based on classification. Auto-saves to `.tmp/due_diligence_state.json`.
4. **04_investor_targeting.py** → Finds target audiences and creates outreach email templates.
5. **05_pitch_deck.py** → Generates the pitch deck using accumulated context.
6. **06_listing_generation.py** → Generates marketplace listings based on confidentiality settings.
7. **07_deal_structuring.py** → Suggests deal structures depending on seller preferences.

**Support Modules (trigger-based, not strictly sequential):**
- **09_nda_generator.py** → Triggered when a buyer expresses interest (e.g., after Module 04 outreach). Requires buyer name and city. Auto-saves to `.tmp/nda_[buyer_name].md`.
- **10_data_room_tracker.py** → Triggered after Module 03. Used incrementally as the seller gathers documents. Reads/updates `.tmp/due_diligence_state.json`.
- **11_buyer_lens_simulator.py** → Triggered after Module 02 Valuation and before Module 07 Deal Structuring. Prepares the seller for buyer objections.

*(Modules can be run out of order if the user only wants specific outputs, but missing dependencies must be prompted for.)*

## Execution
Run `execution/00_session_manager.py` to initialize, view, update, or clear the globally shared session state in memory.

## Output
A JSON representation of the current session state.
