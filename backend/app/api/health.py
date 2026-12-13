from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

router = APIRouter(tags=["System"])


@router.get("/health")
async def health_check(request: Request) -> JSONResponse:
    http_client = getattr(request.app.state, "http_client", None)
    is_healthy = http_client is not None and not http_client.is_closed

    if not is_healthy:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "unhealthy", "http_client": "closed"},
        )

    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"status": "ok"},
    )
