from app.nodes.registry import NodeRegistry
from app.shemas.http_node import (
    ExecutePayload,
    ExecuteResult,
)


async def executor(payload: ExecutePayload, registry: NodeRegistry) -> ExecuteResult:
    node = registry.get(payload.type)
    return await node.execute(payload)
