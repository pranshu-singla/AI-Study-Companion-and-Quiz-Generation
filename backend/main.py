from fastapi import FastAPI

from backend.api.health import router as health_router
from backend.api.upload import router as upload_router
from backend.api.chat import router as chat_router
from backend.api.quiz import router as quiz_router
from backend.api.evaluation import router as evaluation_router
from backend.api.summary import router as summary_router
from backend.api.dashboard import router as dashboard_router

app = FastAPI(
    title="AI Study Companion",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(upload_router)
app.include_router(chat_router)
app.include_router(quiz_router)
app.include_router(evaluation_router)
app.include_router(summary_router)
app.include_router(dashboard_router)