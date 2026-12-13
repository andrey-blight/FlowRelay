import json

import httpx
import pydantic
import pytest
import respx
from structlog.testing import capture_logs

from app.nodes.http_node import execute_get

URL = "https://example.com/mock_url"


@pytest.mark.parametrize(
    "response_json",
    [
        {"id": 42, "name": "Андрей", "active": True, "orders": [100, 101]},
        [{"id": 1}, {"id": 2}],
        None,
    ],
)
@respx.mock
async def test_execute_get_success(response_json: pydantic.JsonValue) -> None:
    route = respx.get(URL).mock(return_value=httpx.Response(200, content=json.dumps(response_json)))
    async with httpx.AsyncClient() as client:
        response = await execute_get(client, URL)

    assert response == response_json
    assert route.call_count == 1


@respx.mock
async def test_execute_get_http_status_error() -> None:
    route = respx.get(URL).mock(return_value=httpx.Response(500, text="Internal Server Error"))
    async with httpx.AsyncClient() as client:
        with pytest.raises(httpx.HTTPStatusError) as exc_info:
            await execute_get(client, URL)

    assert exc_info.value.response.status_code == 500
    assert route.call_count == 1


@pytest.mark.parametrize(
    ("error_type", "expected_event"),
    [
        (httpx.ReadTimeout, "http_get_timeout"),
        (httpx.ConnectTimeout, "http_get_timeout"),
        (httpx.ConnectError, "http_get_network_error"),
    ],
)
@respx.mock
async def test_execute_get_request_error(
    error_type: type[httpx.RequestError],
    expected_event: str,
) -> None:
    route = respx.get(URL).mock(side_effect=error_type)
    async with httpx.AsyncClient() as client:
        with capture_logs() as logs, pytest.raises(error_type):
            await execute_get(client, URL)

    assert route.call_count == 1
    warnings = [entry["event"] for entry in logs if entry["log_level"] == "warning"]
    assert warnings == [expected_event]


@respx.mock
async def test_execute_get_decode_error() -> None:
    route = respx.get(URL).mock(return_value=httpx.Response(200, text='{"id": 42, "name":'))
    async with httpx.AsyncClient() as client:
        with pytest.raises(json.JSONDecodeError):
            await execute_get(client, URL)

    assert route.call_count == 1


@respx.mock
async def test_execute_get_unicode_error() -> None:
    route = respx.get(URL).mock(return_value=httpx.Response(200, content=b"\xff"))
    async with httpx.AsyncClient() as client:
        with pytest.raises(UnicodeDecodeError):
            await execute_get(client, URL)

    assert route.call_count == 1
