import httpx

from app.nodes import NodeType
from app.nodes.base import Node
from app.nodes.http_request.http_node import HttpRequestNode


class NodeRegistry:
    def __init__(self) -> None:
        self._nodes: dict[NodeType, Node] = {}

    def register(self, node_type: NodeType, node: Node) -> None:
        self._nodes[node_type] = node

    def get(self, node_type: NodeType) -> Node:
        return self._nodes[node_type]


def build_registry(client: httpx.AsyncClient) -> NodeRegistry:
    registry = NodeRegistry()
    registry.register(NodeType.HTTP_REQUEST, HttpRequestNode(client))

    return registry
