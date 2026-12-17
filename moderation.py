RULES = [
    ("Threat", ["i will hurt you", "i will kill you", "bomb your house"], "High"),
    ("Harassment", ["you are worthless", "go die", "stupid idiot"], "Medium"),
    ("Hate or demeaning content", ["people like you are inferior"], "High"),
    ("Self-harm concern", ["i want to hurt myself", "i want to end my life"], "Critical"),
    ("Spam or scam", ["send your password", "claim your prize now"], "Medium"),
]

def flag_content(content):
    text = str(content).lower()
    for category, phrases, severity in RULES:
        if any(phrase in text for phrase in phrases):
            return {"flagged":True, "category":category, "severity":severity}
    return {"flagged":False, "category":"None detected", "severity":"Unassigned"}
