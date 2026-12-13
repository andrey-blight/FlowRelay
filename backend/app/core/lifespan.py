from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI

from app.core import settings
from app.nodes.registry import build_registry


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    async with httpx.AsyncClient(timeout=settings.httpx_timeout) as client:
        app.state.http_client = client
        app.state.registry = build_registry(client)
        yield
