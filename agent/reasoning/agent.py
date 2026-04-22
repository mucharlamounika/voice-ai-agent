from agent.tools.appointment_tool import AppointmentTool
from memory.session_memory import SessionMemory

class VoiceAgent:
    def __init__(self):
        self.memory = SessionMemory()
        self.tool = AppointmentTool()

    def process(self, text: str) -> str:
        intent = self.detect_intent(text)
        if intent == "book":
            result = self.tool.book(text)
            self.memory.store("last_action", result)
            return f"Your appointment is booked: {result}"
        return "Sorry, I didn’t understand."

    def detect_intent(self, text: str) -> str:
        if "book" in text.lower():
            return "book"
        return "unknown"
