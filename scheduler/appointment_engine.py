class AppointmentEngine:
    def __init__(self):
        self.appointments = []

    def book(self, patient_id, doctor_id, date, time):
        appt = {"patient": patient_id, "doctor": doctor_id, "date": date, "time": time}
        self.appointments.append(appt)
        return appt

    def cancel(self, appointment_id):
        # Simplified cancellation
        return {"status": "cancelled", "id": appointment_id}

    def list(self, patient_id):
        return [a for a in self.appointments if a["patient"] == patient_id]
