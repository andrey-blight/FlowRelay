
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
