from typing import Protocol

from app.contract.execution import ExecutePayload, NodeResult


class Node(Protocol):
    async def execute(self, payload: ExecutePayload) -> NodeResult: ...
