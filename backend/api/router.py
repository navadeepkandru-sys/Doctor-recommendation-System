from fastapi import APIRouter

from backend.api.routes.symptom_routes import router as symptom_router
from backend.api.routes.doctor_routes import router as doctor_router
from backend.api.routes.appointment_routes import router as appointment_router


api_router = APIRouter()

api_router.include_router(
    symptom_router,
    prefix="/symptoms",
    tags=["Symptoms"]
)

api_router.include_router(
    doctor_router,
    prefix="/doctors",
    tags=["Doctors"]
)

api_router.include_router(
    appointment_router,
    prefix="/appointments",
    tags=["Appointments"]
)