from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.api.dependencies import HttpClientDep
from app.nodes.http_node import execute_get

router = APIRouter(prefix="/nodes", tags=["Nodes"])


@router.get("/http_get")
async def test_http_node(
    url: str,
    client: HttpClientDep,
) -> JSONResponse:
    result = await execute_get(client=client, url=url)
    return JSONResponse(status_code=status.HTTP_200_OK, content=result)
