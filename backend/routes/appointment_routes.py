from fastapi import APIRouter
from backend.controllers.appointment_controller import book_appointment

router = APIRouter()

@router.post("/book")
def book(patient_id: int, doctor_id: int, date: str, time: str):
    return book_appointment(patient_id, doctor_id, date, time)

