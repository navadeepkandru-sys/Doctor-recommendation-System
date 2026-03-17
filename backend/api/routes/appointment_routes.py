from fastapi import APIRouter
from backend.services.appointment_service import AppointmentService

router = APIRouter()

appointment_service = AppointmentService()


@router.post("/book")
def book_appointment(data: dict):

    doctor = data.get("doctor")
    time_slot = data.get("time")

    result = appointment_service.book(doctor, time_slot)

    return result