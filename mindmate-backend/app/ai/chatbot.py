from app.ai.sentiment import analyze_sentiment
from app.ai.intent import detect_intent
from app.ai.safety import is_crisis, CRISIS_MESSAGE

def generate_reply(message: str, memory: str | None = None) -> str:
    if is_crisis(message):
        return CRISIS_MESSAGE

    sentiment = analyze_sentiment(message)
    intent = detect_intent(message)

    if intent == "stress":
        return "That sounds stressful. Want to tell me what part is bothering you most?"
    if sentiment < -0.3:
        return "I’m here with you. Want to talk a bit more about what’s been weighing on you?"
    return "I hear you. Tell me more 💙"