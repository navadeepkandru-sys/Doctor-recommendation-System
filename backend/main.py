from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.router import api_router

# 🔥 LOAD ENV VARIABLES (VERY IMPORTANT)
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(
    title="AI Doctor Recommendation Agent",
    description="Symptom based doctor routing system",
    version="1.0"
)

# ✅ CORS (for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Routes
app.include_router(api_router)


@app.get("/")
def root():
    return {"message": "AI Doctor Agent Running"}