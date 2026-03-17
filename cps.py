import os

folders = [

    "frontend/app",
    "frontend/components",
    "frontend/services",
    "frontend/hooks",
    "frontend/types",
    "frontend/styles",

    "backend/api/routes",
    "backend/core",
    "backend/services",
    "backend/agents",

    "backend/models/symptom_extraction",
    "backend/models/specialty_classifier",
    "backend/models/embeddings",

    "backend/vector_db",
    "backend/database",
    "backend/workers",
    "backend/utils",

    "datasets",
    "vector_store",
    "docker",
    "scripts",
    "docs",
    "tests"
]

files = [

    "backend/main.py",

    "backend/api/router.py",
    "backend/api/routes/symptom_routes.py",
    "backend/api/routes/doctor_routes.py",
    "backend/api/routes/appointment_routes.py",

    "backend/core/config.py",
    "backend/core/logging.py",

    "backend/services/symptom_service.py",
    "backend/services/doctor_service.py",
    "backend/services/appointment_service.py",

    "backend/agents/symptom_agent.py",
    "backend/agents/specialty_agent.py",
    "backend/agents/doctor_agent.py",
    "backend/agents/scheduling_agent.py",

    "backend/models/symptom_extraction/biobert_model.py",
    "backend/models/specialty_classifier/distilbert_model.py",
    "backend/models/embeddings/embedding_model.py",

    "backend/vector_db/faiss_index.py",
    "backend/vector_db/vector_store.py",

    "backend/database/connection.py",
    "backend/database/models.py",
    "backend/database/crud.py",

    "backend/workers/queue_worker.py",

    "backend/utils/text_cleaning.py",
    "backend/utils/helpers.py",

    "scripts/create_index.py",
    "scripts/seed_database.py",

    "docs/architecture.md",
    "docs/agents.md",
    "docs/api.md",

    "tests/test_agents.py",
    "tests/test_api.py",

    "docker/backend.Dockerfile",
    "docker/frontend.Dockerfile",

    "README.md",
    "requirements.txt",
    ".env",
    "docker-compose.yml"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

for file in files:
    open(file, "w").close()

print("Project structure created successfully!")