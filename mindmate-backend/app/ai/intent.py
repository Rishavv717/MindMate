def detect_intent(text: str) -> str:
    t = text.lower()
    if any(x in t for x in ["exam", "study", "college"]):
        return "stress"
    if any(x in t for x in ["sad", "lonely", "empty"]):
        return "low_mood"
    return "general"