from typing import Annotated

import httpx
from fastapi import Depends, Request

from app.nodes.registry import NodeRegistry


def get_http_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.http_client


def get_node_registry(request: Request) -> NodeRegistry:
    return request.app.state.registry


HttpClientDep = Annotated[httpx.AsyncClient, Depends(get_http_client)]

NodeRegistryDep = Annotated[NodeRegistry, Depends(get_node_registry)]
