from typing import Protocol

from app.shemas.http_node import ExecutePayload, ExecuteResult


class Node(Protocol):
    async def execute(self, payload: ExecutePayload) -> ExecuteResult: ...
