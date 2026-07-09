from fastapi import FastAPI

from backend.app.api.v1.routes.health import router as health_router
from backend.app.api.v1.routes.audio import router as audio_router
from backend.app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="AI Voice-Based Government Form Assistant",
    version=settings.PROJECT_VERSION
)

app.include_router(health_router)
app.include_router(audio_router)