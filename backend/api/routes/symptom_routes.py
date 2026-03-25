from fastapi import APIRouter
from backend.services.symptom_service import SymptomService

router = APIRouter()

service = SymptomService()


@router.post("/analyze")
def analyze(data: dict):

    symptoms = data.get("symptoms")
    location = data.get("location", "Chennai")

    return service.analyze(symptoms, location) 
