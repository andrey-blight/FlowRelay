from app.contract.execution import ExecutePayload, NodeResult
from app.nodes.registry import NodeRegistry


async def executor(payload: ExecutePayload, registry: NodeRegistry) -> NodeResult:
    node = registry.get(payload.type)
    return await node.execute(payload)
