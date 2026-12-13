from fastapi import APIRouter

from app import worker
from app.api.dependencies import HttpClientDep
from app.shemas.http_node import ExecuteRequest, ExecuteResponse

router = APIRouter(prefix="/nodes", tags=["Nodes"])


@router.post("/execute")
async def execute(
    client: HttpClientDep,
    request: ExecuteRequest,
) -> ExecuteResponse:
    return ExecuteResponse(
        run_id=request.run_id,
        node_id=request.node_id,
        attempt_id=request.attempt_id,
        result=await worker.executor(request.payload, client),
    )
