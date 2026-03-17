from fastapi import APIRouter
from backend.services.doctor_service import DoctorService

router = APIRouter()

doctor_service = DoctorService()


@router.get("/recommend")
def recommend_doctor(specialty: str):

    doctors = doctor_service.get_doctors_by_specialty(specialty)

    return {
        "specialty": specialty,
        "recommended_doctors": doctors
    }