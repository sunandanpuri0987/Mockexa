"""Optional, privacy-first production error monitoring."""
from __future__ import annotations

import logging
from typing import Any

import sentry_sdk

from app.config import Settings

logger = logging.getLogger("mockexa.monitoring")

_SENSITIVE_HEADERS = {
    "authorization",
    "cookie",
    "set-cookie",
    "x-api-key",
}


def scrub_sensitive_event(event: dict[str, Any], _hint: dict[str, Any]) -> dict[str, Any]:
    """Remove interview content and identity before an event leaves Mockexa."""
    event.pop("user", None)
    request = event.get("request")
    if isinstance(request, dict):
        request.pop("data", None)
        request.pop("cookies", None)
        headers = request.get("headers")
        if isinstance(headers, dict):
            request["headers"] = {
                key: value
                for key, value in headers.items()
                if str(key).casefold() not in _SENSITIVE_HEADERS
            }
    return event


def init_error_monitoring(settings: Settings) -> bool:
    """Initialize Sentry when configured; otherwise leave monitoring inactive."""
    if not settings.sentry_dsn:
        logger.info("Error monitoring disabled: SENTRY_DSN is not configured")
        return False

    sentry_sdk.init(
        dsn=settings.sentry_dsn,
        environment=settings.environment,
        release=settings.sentry_release,
        traces_sample_rate=max(0.0, min(settings.sentry_traces_sample_rate, 1.0)),
        send_default_pii=False,
        before_send=scrub_sensitive_event,
    )
    logger.info("Error monitoring enabled for environment=%s", settings.environment)
    return True
