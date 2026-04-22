def detect_language(text: str) -> str:
    if any(word in text for word in ["mañana", "doctor"]):
        return "es"
    return "en"
