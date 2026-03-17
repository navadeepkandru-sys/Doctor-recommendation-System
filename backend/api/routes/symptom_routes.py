from fastapi import APIRouter
from backend.services.symptom_service import SymptomService

router = APIRouter()

symptom_service = SymptomService()


@router.post("/analyze")
def analyze_symptoms(data: dict):

    text = data.get("symptoms")

    result = symptom_service.process_symptoms(text)

    return {
        "input": text,
        "analysis": result
    }