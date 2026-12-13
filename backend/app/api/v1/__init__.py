from fastapi import APIRouter

from app.api.v1 import http_node

api_v1_router = APIRouter(prefix="/api/v1")

api_v1_router.include_router(http_node.router)
