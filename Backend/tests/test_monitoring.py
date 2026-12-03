from unittest.mock import patch

from app.config import Settings
from app.monitoring import init_error_monitoring, scrub_sensitive_event


def test_monitoring_stays_disabled_without_dsn():
    with patch("app.monitoring.sentry_sdk.init") as sentry_init:
        assert init_error_monitoring(Settings(sentry_dsn=None)) is False
        sentry_init.assert_not_called()


def test_monitoring_initializes_with_privacy_defaults():
    settings = Settings(
        environment="production",
        sentry_dsn="https://public@example.ingest.sentry.io/123",
        sentry_release="abc123",
        sentry_traces_sample_rate=0.05,
    )
    with patch("app.monitoring.sentry_sdk.init") as sentry_init:
        assert init_error_monitoring(settings) is True

    kwargs = sentry_init.call_args.kwargs
    assert kwargs["send_default_pii"] is False
    assert kwargs["environment"] == "production"
    assert kwargs["release"] == "abc123"
    assert kwargs["traces_sample_rate"] == 0.05
    assert kwargs["before_send"] is scrub_sensitive_event


def test_sensitive_request_content_is_removed():
    event = {
        "user": {"id": "private-user"},
        "request": {
            "data": {"answer": "private interview response"},
            "cookies": {"session": "secret"},
            "headers": {
                "Authorization": "Bearer secret",
                "Cookie": "session=secret",
                "Content-Type": "application/json",
            },
        },
    }

    scrubbed = scrub_sensitive_event(event, {})
    assert "user" not in scrubbed
    assert "data" not in scrubbed["request"]
    assert "cookies" not in scrubbed["request"]
    assert scrubbed["request"]["headers"] == {"Content-Type": "application/json"}
