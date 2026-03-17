from fastapi import FastAPI
from backend.api.router import api_router

app = FastAPI(
    title="AI Doctor Recommendation Agent",
    description="Symptom based doctor routing system",
    version="1.0"
)

app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "AI Doctor Agent Running"}