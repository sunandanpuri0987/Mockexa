from __future__ import annotations

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.config import Settings, get_settings

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str
    environment: str
    gemini_configured: bool
    error_monitoring_configured: bool


@router.get("/health", response_model=HealthResponse)
def health(settings: Settings = Depends(get_settings)):
    return HealthResponse(
        status="ok",
        environment=settings.environment,
        gemini_configured=bool(settings.gemini_api_key),
        error_monitoring_configured=bool(settings.sentry_dsn),
    )
