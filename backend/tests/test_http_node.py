import json
from http import HTTPMethod, HTTPStatus

import httpx
import pytest
import respx
from pydantic import HttpUrl

from app.nodes.http_node import execute_get
from app.nodes.shemas import HttpNodeError, HttpNodeErrorKind, HttpNodeOutput, HttpNodeParams

URL = "https://example.com/mock_url"


@pytest.mark.parametrize(
    "output",
    [
        HttpNodeOutput(
            status_code=HTTPStatus.OK,
            body={"id": 42, "name": "Андрей", "active": True, "orders": [100, 101]},
        ),
        HttpNodeOutput(status_code=HTTPStatus.OK, body=[{"id": 1}, {"id": 2}]),
        HttpNodeOutput(status_code=HTTPStatus.OK, body=None),
    ],
)
@respx.mock
async def test_execute_get_success(output: HttpNodeOutput) -> None:
    route = respx.get(URL).mock(
        return_value=httpx.Response(output.status_code, content=json.dumps(output.body))
    )
    async with httpx.AsyncClient() as client:
        response = await execute_get(
            client, HttpNodeParams(method=HTTPMethod.GET, url=HttpUrl(URL))
        )

    assert response == output
    assert route.call_count == 1


@respx.mock
async def test_execute_get_http_status_error() -> None:
    route = respx.get(URL).mock(return_value=httpx.Response(500, text="Internal Server Error"))
    async with httpx.AsyncClient() as client:
        response = await execute_get(
            client, HttpNodeParams(method=HTTPMethod.GET, url=HttpUrl(URL))
        )

    assert response == HttpNodeError(kind=HttpNodeErrorKind.BAD_STATUS)
    assert route.call_count == 1


@pytest.mark.parametrize(
    ("error_type", "expected_kind"),
    [
        (httpx.ReadTimeout, HttpNodeErrorKind.TIMEOUT),
        (httpx.ConnectTimeout, HttpNodeErrorKind.TIMEOUT),
        (httpx.ConnectError, HttpNodeErrorKind.NETWORK_ERROR),
    ],
)
@respx.mock
async def test_execute_get_request_error(
    error_type: type[httpx.RequestError],
    expected_kind: HttpNodeErrorKind,
) -> None:
    route = respx.get(URL).mock(side_effect=error_type)
    async with httpx.AsyncClient() as client:
        response = await execute_get(
            client, HttpNodeParams(method=HTTPMethod.GET, url=HttpUrl(URL))
        )

    assert response == HttpNodeError(kind=expected_kind)
    assert route.call_count == 1


@respx.mock
async def test_execute_get_decode_error() -> None:
    route = respx.get(URL).mock(return_value=httpx.Response(200, text='{"id": 42, "name":'))
    async with httpx.AsyncClient() as client:
        response = await execute_get(
            client, HttpNodeParams(method=HTTPMethod.GET, url=HttpUrl(URL))
        )

    assert response == HttpNodeError(kind=HttpNodeErrorKind.DECODE_ERROR)
    assert route.call_count == 1


@respx.mock
async def test_execute_get_unicode_error() -> None:
    route = respx.get(URL).mock(return_value=httpx.Response(200, content=b"\xff"))
    async with httpx.AsyncClient() as client:
        response = await execute_get(
            client, HttpNodeParams(method=HTTPMethod.GET, url=HttpUrl(URL))
        )

    assert response == HttpNodeError(kind=HttpNodeErrorKind.DECODE_ERROR)
    assert route.call_count == 1
