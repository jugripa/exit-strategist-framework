import json
import os
import argparse

STATE_FILE = '.tmp/due_diligence_state.json'

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}

def save_state(data):
    if not os.path.exists('.tmp'):
        os.makedirs('.tmp')
    with open(STATE_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def update_checklist(document_name, status):
    state = load_state()
    if not state or 'Checklist' not in state:
        return {"error": "Checklist not found in memory. Run 03_due_diligence.py first to build the baseline."}
    
    found = False
    for category, items in state['Checklist'].items():
        for item in items:
            if document_name.lower() in item.get("Document", "").lower():
                item["Status"] = status
                found = True
                break
        if found:
            break
            
    if not found:
        return {"error": f"Document matching '{document_name}' not found in checklist."}
        
    # Recalculate score
    total_items = 0
    available_items = 0
    for category, items in state['Checklist'].items():
        total_items += len(items)
        available_items += sum(1 for item in items if item.get('Status', '').lower() == 'available')
        
    score = (available_items / total_items * 100) if total_items > 0 else 0
    state['Readiness_Score'] = f"{round(score, 1)}%"
    
    save_state(state)
    return state

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Data Room Checklist Persistent Tracker")
    parser.add_argument('--action', choices=['view', 'update'], required=True)
    parser.add_argument('--document', type=str, help="Document name to update")
    parser.add_argument('--status', choices=['Available', 'Pending', 'Missing'], help="New document status")
    
    args = parser.parse_args()
    
    if args.action == 'view':
        state = load_state()
        if not state:
            print(json.dumps({"error": "No checklist state found in memory."}))
        else:
            print(json.dumps(state, indent=2))
    elif args.action == 'update':
        if not args.document or not args.status:
            print(json.dumps({"error": "Both --document and --status are required for update action."}))
        else:
            updated = update_checklist(args.document, args.status)
            print(json.dumps(updated, indent=2))
