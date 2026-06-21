import json
import os
import argparse

SESSION_FILE = os.getenv("SESSION_FILE", ".tmp/session.json")

def load_session():
    if not os.path.exists('.tmp'):
        os.makedirs('.tmp')
    if os.path.exists(SESSION_FILE):
        with open(SESSION_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {}
    return {}

def save_session(data):
    if not os.path.exists('.tmp'):
        os.makedirs('.tmp')
    with open(SESSION_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def update_session(key, value):
    session = load_session()
    # allow nested updates for dictionaries or lists passed as strings
    if isinstance(value, str):
        try:
             # try to parse as json string if possible
             parsed_value = json.loads(value)
             session[key] = parsed_value
        except json.JSONDecodeError:
             session[key] = value
    else:
        session[key] = value
    save_session(session)
    return session

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Session Manager for Memory")
    parser.add_argument('--action', choices=['view', 'update', 'clear'], required=True)
    parser.add_argument('--key', type=str, help="Key to update in session state")
    parser.add_argument('--value', type=str, help="Value to update (can be JSON string)")
    
    args = parser.parse_args()
    
    if args.action == 'clear':
        if os.path.exists(SESSION_FILE):
            os.remove(SESSION_FILE)
        print(json.dumps({"status": "Session cleared", "session": {}}))
    elif args.action == 'update':
        if not args.key or args.value is None:
            print(json.dumps({"error": "Both --key and --value are required for update action."}))
        else:
            updated = update_session(args.key, args.value)
            print(json.dumps({"status": "Session updated", "session": updated}))
    elif args.action == 'view':
        session = load_session()
        print(json.dumps({"session": session}, indent=2))
