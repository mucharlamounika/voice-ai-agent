from backend.controllers.appointment_controller import book_appointment

class AppointmentTool:
    def book(self, text: str):
        # Simplified parsing
        patient_id, doctor_id, date, time = 1, 101, "2026-04-22", "10:00"
        return book_appointment(patient_id, doctor_id, date, time)
