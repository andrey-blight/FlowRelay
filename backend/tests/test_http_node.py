
import json

import httpx
import pydantic
import pytest
import respx

from app.nodes.http_node import execute_get

URL = "https://example.com/mock_url"

@pytest.mark.parametrize(
        "response_json",
        [
            {"id": 42,"name": "Андрей","active": True,"orders": [100, 101]},
            [{"id": 1}, {"id": 2}],
            None
        ],
)
@respx.mock
async def test_execute_get_success(response_json: pydantic.JsonValue) -> None:
    route = respx.get(URL).mock(
        return_value=httpx.Response(200, content=json.dumps(response_json))
    )
    async with httpx.AsyncClient() as client:
        response = await execute_get(client, URL)

    assert response == response_json
    assert route.called


@respx.mock
async def test_execute_get_http_status_error() -> None:
    route = respx.get(URL).mock(
        return_value=httpx.Response(500, json={"reason": "Internal server error"})
    )
    async with httpx.AsyncClient() as client:
        with pytest.raises(httpx.HTTPStatusError) as exc_info:
            await execute_get(client, URL)

    assert exc_info.value.response.status_code == 500
    assert route.called


@respx.mock
async def test_execute_get_read_timeout_error() -> None:
    route = respx.get(URL).mock(
        side_effect=httpx.ReadTimeout("The read operation timed out")
    )
    async with httpx.AsyncClient() as client:
        with pytest.raises(httpx.ReadTimeout):
            await execute_get(client, URL)

    assert route.called

@respx.mock
async def test_execute_get_connection_timeout_error() -> None:
    route = respx.get(URL).mock(
        side_effect=httpx.ConnectTimeout("The read operation timed out")
    )
    async with httpx.AsyncClient() as client:
        with pytest.raises(httpx.ConnectTimeout):
            await execute_get(client, URL)

    assert route.called

@respx.mock
async def test_execute_get_decode_error() -> None:
    route = respx.get(URL).mock(
        return_value=httpx.Response(200, text='{"id": 42, "name":')
    )
    async with httpx.AsyncClient() as client:
        with pytest.raises(json.JSONDecodeError):
            await execute_get(client, URL)

    assert route.called

@respx.mock
async def test_execute_get_unicode_error() -> None:
    route = respx.get(URL).mock(
        return_value=httpx.Response(200, content=b"\xff")
    )
    async with httpx.AsyncClient() as client:
        with pytest.raises(UnicodeDecodeError):
            await execute_get(client, URL)

    assert route.called
