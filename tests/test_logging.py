import logging

import pytest

import services.user_service as service

from requests import Response

def test_critical_missing_base_url(monkeypatch, caplog):
    monkeypatch.setattr(service, "BASE_URL", "")

    with caplog.at_level(logging.CRITICAL, logger="api_tests"):
        with pytest.raises(ValueError, match="BASE_URL is not configured"):
            service.UserService()

    assert (
        "api_tests",
        logging.CRITICAL,
        "BASE_URL is not configured"
    ) in caplog.record_tuples


@pytest.mark.parametrize(
    "status_code, expected_level",
    [
        (401, logging.WARNING),
        (403, logging.WARNING),
        (500, logging.ERROR),
        (503, logging.ERROR),
    ]
)
def test_http_response_logging(status_code, expected_level, caplog):
    response = Response()
    response.status_code = status_code

    user_service = service.UserService()

    with caplog.at_level(logging.WARNING, logger="api_tests"):
        user_service._log_response(response, "Login")

    assert (
        "api_tests",
        expected_level,
        f"Login returned status {status_code}"
    ) in caplog.record_tuples
