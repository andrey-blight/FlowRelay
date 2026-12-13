import httpx

from app.nodes import NodeType
from app.nodes.http_node import execute_get
from app.nodes.shemas import HttpNodeOutput
from app.shemas.http_node import (
    ExecuteFailedResult,
    ExecutePayload,
    ExecuteResult,
    ExecuteSuccessResult,
)


async def executor(payload: ExecutePayload, client: httpx.AsyncClient) -> ExecuteResult:
    if payload.type == NodeType.HTTP_REQUEST:
        output = await execute_get(client, payload.params)
    if isinstance(output, HttpNodeOutput):
        return ExecuteSuccessResult(output=output)
    return ExecuteFailedResult(error=output)
