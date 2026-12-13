from fastapi import FastAPI

from app.api import health, v1
from app.core.lifespan import lifespan
from app.core.logging import setup_logging

setup_logging(json_logs=False)

app = FastAPI(lifespan=lifespan)
app.include_router(health.router)
app.include_router(v1.api_v1_router)
