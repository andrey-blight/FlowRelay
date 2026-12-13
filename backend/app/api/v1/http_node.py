from fastapi import APIRouter

from app.api.dependencies import HttpClientDep
from app.nodes.shemas import HttpNodeOutput
from app.shemas.http_node import ExecuteRequest, ExecuteResponse, ExecuteResult

router = APIRouter(prefix="/nodes", tags=["Nodes"])


@router.post("/execute")
async def execute(
    client: HttpClientDep,  # noqa: ARG001
    request: ExecuteRequest,
) -> ExecuteResponse:
    return ExecuteResponse(
        run_id=request.run_id,
        node_id=request.node_id,
        attempt_id=request.attempt_id,
        result=ExecuteResult(
            status="success", output=HttpNodeOutput(status=200, body={"success": True})
        ),
    )
