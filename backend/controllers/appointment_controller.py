from scheduler.appointment_engine import AppointmentEngine

engine = AppointmentEngine()

def book_appointment(patient_id, doctor_id, date, time):
    return engine.book(patient_id, doctor_id, date, time)

def cancel_appointment(appointment_id):
    return engine.cancel(appointment_id)

def list_appointments(patient_id):
    return engine.list(patient_id)

