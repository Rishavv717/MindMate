CRISIS_KEYWORDS = ["kill myself", "suicide", "end it all", "die"]

def is_crisis(text: str) -> bool:
    return any(k in text.lower() for k in CRISIS_KEYWORDS)

CRISIS_MESSAGE = (
    "I’m really glad you told me this. "
    "You’re not alone. "
    "If things feel overwhelming right now, "
    "please consider reaching out to someone you trust or a local helpline.\n\n"
    "🇮🇳 AASRA: 91-22-27546669"
)