import logging

import pytest

import json

import html

from pytest_html import extras
from pytest_metadata.plugin import metadata_key
from api.auth_api import AuthAPI
from api.booking_api import BookingAPI
from api.client import APIClient
from config import BASE_URL, PASSWORD, USERNAME
from data.booking_data import build_booking
logger = logging.getLogger(__name__)
@pytest.fixture(scope="session")
def api_client():
    client = APIClient(BASE_URL)
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_api(api_client):
    return AuthAPI(api_client)


@pytest.fixture(scope="session")
def booking_api(api_client):
    return BookingAPI(api_client)


@pytest.fixture(scope="session")
def auth_token(auth_api):
    response = auth_api.create_token(USERNAME, PASSWORD)
    assert response.status_code == 200, (
        f"Authentication failed: {response.status_code} {response.text}"
    )
    data = response.json()
    assert isinstance(data.get("token"), str) and data["token"], (
        f"Token missing from response: {data}"
    )
    return data["token"]


@pytest.fixture
def created_booking(booking_api, auth_token):
    response = booking_api.create_booking(build_booking())
    assert response.status_code == 200, (
        f"Booking creation failed: {response.status_code} {response.text}"
    )
    data = response.json()
    booking_id = data.get("bookingid")
    assert isinstance(booking_id, int), f"Invalid booking response: {data}"
    logger.info("Created test booking: %s", booking_id)
    yield booking_id
    cleanup = booking_api.delete_booking(booking_id, auth_token)
    if cleanup.status_code not in (201, 404):
        logger.warning(
            "Cleanup for booking %s returned %s: %s",
            booking_id, cleanup.status_code, cleanup.text
        )


def pytest_configure(config):
    metadata = config.stash[metadata_key]
    metadata["Проект"] = "API Testing Framework"
    metadata["Base URL"] = BASE_URL
    metadata["Окружение"] = "test"
    metadata.pop("Packages", None)
    metadata.pop("Plugins", None)


def pytest_html_report_title(report):
    report.title = "Отчёт автотестов API"


def pytest_html_results_table_header(cells):
    cells.insert(2, "<th>Description</th>")
    cells.pop()  # убрать колонку Links


def pytest_html_results_table_row(report, cells):
    description = html.escape(getattr(report, "description", ""))
    cells.insert(2, f"<td>{description}</td>")
    cells.pop()


@pytest.fixture
def report_log():
    """Список строк, которые попадут в отчёт для конкретного теста."""
    return []


def log_response(log, response):
    """Добавляет запрос и ответ (библиотека requests) в лог теста."""
    req = response.request
    log.append(f"REQUEST:  {req.method} {req.url}")
    if req.body:
        body = req.body.decode("utf-8", errors="replace") if isinstance(req.body, bytes) else req.body
        log.append(f"BODY:     {body}")
    log.append(f"RESPONSE: {response.status_code} ({response.elapsed.total_seconds():.2f}s)")
    try:
        log.append(json.dumps(response.json(), indent=2, ensure_ascii=False))
    except ValueError:
        log.append(response.text)
    log.append("-" * 60)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    func = getattr(item, "function", None)
    report.description = (func.__doc__ or "").strip() if func else ""

    if report.when == "call" and "report_log" in item.funcargs:
        log = item.funcargs["report_log"]
        if log:
            report.extras = getattr(report, "extras", [])
            report.extras.append(extras.text("\n".join(log), name="Запросы и ответы"))