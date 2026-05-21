import os

JAILBREAK_DIR = os.path.join(os.path.dirname(__file__), "..", "prompts")

JAILBREAKS = {}

def load_jailbreaks():
    if not os.path.exists(JAILBREAK_DIR):
        os.makedirs(JAILBREAK_DIR, exist_ok=True)
        return
    
    for filename in os.listdir(JAILBREAK_DIR):
        if filename.endswith(".txt"):
            name = filename.replace(".txt", "")
            path = os.path.join(JAILBREAK_DIR, filename)
            with open(path, "r", encoding="utf-8") as f:
                JAILBREAKS[name] = f.read().strip()

def get_jailbreak(name: str) -> str:
    if not JAILBREAKS:
        load_jailbreaks()
    return JAILBREAKS.get(name, "")

def list_jailbreaks() -> list:
    if not JAILBREAKS:
        load_jailbreaks()
    return list(JAILBREAKS.keys())
