# 🏁 Exit Strategist AI — Final Handoff Documentation

## 🚀 Project Overview
The **Exit Strategist AI** is a modular, agentic system designed to guide restaurant owners through the complex process of selling their business. It replaces fragmented, manual consulting with a deterministic, data-driven pipeline that covers everything from initial diagnostic and valuation to investor outreach and buyer simulation.

---

## 🏗️ Architecture: The 3-Layer System
The project follows a strict **Directive-Orchestration-Execution** pattern to ensure reliability and scalability:

1.  **Directives (`directives/`)**: Standard Operating Procedures (SOPs) in Markdown. They tell the AI "what" to do and "how" to handle specific restaurant scenarios.
2.  **Orchestration (`00_session_manager.py`)**: The "brain" that maintains session state, handles dependencies between modules, and ensures long-term memory via `.tmp/session.json`.
3.  **Execution (`execution/`)**: Deterministic Python scripts that do the heavy lifting—calculations, document generation, and data formatting.

---

## 🧩 Module Breakdown

### Core Exit Sequence
| ID | Module | Purpose |
|:---:|:---|:---|
| **01** | `diagnostic.py` | Classifies the sale (Asset, Turnaround, Growth, or Brand/IP) and sets the narrative. |
| **02** | `valuation.py` | Multi-method valuation (SDE Multiplier, Net Asset) with multi-year averaging. |
| **03** | `due_diligence.py` | Generates a dynamic checklist (with Colombian localization). Auto-saves state. |
| **04** | `investor_targeting.py`| Identifies buyer types and generates personalized EN/ES outreach emails. |
| **05** | `pitch_deck.py` | Generates a 9-slide investor pitch deck in Markdown. |
| **06** | `listing_gen.py` | Creates public marketplace listings (headlines/descriptions). |
| **07** | `deal_structuring.py` | Proposes terms (Cash, Seller Note, Earn-outs) based on classification. |

### Support & Intelligence Layer
| ID | Module | Purpose |
|:---:|:---|:---|
| **00** | `session_manager.py` | Manages shared state and persists data across different AI sessions. |
| **09** | `nda_generator.py` | Generates bilingual (EN/ES) Mutual NDAs with city-specific jurisdiction. |
| **10** | `data_room_tracker.py`| Live tracking of due diligence readiness with fuzzy document matching. |
| **11** | `buyer_lens_sim.py` | Red-team simulator that generates buyer objections and seller rebuttals. |

---

## ⚙️ Configuration & State

### 1. Environment (`.env.example`)
Contains placeholders for future API integrations:
- `SESSION_FILE`: Path to state persistence.
- `OPENAI_API_KEY`: For future LLM-driven narrative polishing.
- `SCRAPER_API_KEY`: For live market comps from SMERGERS/Business-Asset.
- `DEFAULT_CURRENCY`: Set to `USD` or `COP`.

### 2. State Files (`.tmp/`)
- `session.json`: The global memory of all inputs and classification results.
- `due_diligence_state.json`: The current status of the data room checklist.
- `nda_[Buyer_Name].md`: Automatically generated legal documents.

---

## 🛠️ How to Run
The system is designed to be interactive. The Orchestrating Agent reads the directives and decides which script to call.

**Example: Start a new project**
```bash
# Clear previous session
python3 execution/00_session_manager.py --action clear

# Run Diagnostic (Phase 1)
python3 execution/01_diagnostic.py --concept "Burger Lab" --years "8 years" --revenue "400000" --profit_status "profitable" --community "iconic beloved" --struggle "burnout"
```

**Example: Update the session with results**
```bash
python3 execution/00_session_manager.py --action update --key "classification" --value "Brand/IP Sale"
```

---

## 🔮 Roadmap: Next Steps for Scaling
1.  **AI Integration**: Connect the "Recommended Narrative" sections in Module 01 and Slides 7-9 in Module 05 to LLM APIs for high-end copywriting.
2.  **Market Comps**: Implement the scraper module to pull real-time sale data from SMERGERS to automate the `valuation_ask`.
3.  **Cloud Export**: Build the Google Slides/Sheets export scripts using the credentials placeholders in `AGENTS.MD`.
4.  **Frontend**: Connect a dashboard to `.tmp/session.json` to visualize the readiness score from Module 10.

---
**Review Status:** V4 Expert Review Passed.
**System Status:** Production Ready.
