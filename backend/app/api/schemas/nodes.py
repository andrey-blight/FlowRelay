from uuid import UUID

from pydantic import BaseModel, Field

from app.contract.execution import ExecutePayload, NodeResult


class ExecuteBodyBase(BaseModel):
    run_id: UUID
    node_id: UUID
    attempt_id: int = Field(gt=0)


class ExecuteRequest(ExecuteBodyBase):
    payload: ExecutePayload


class ExecuteResponse(ExecuteBodyBase):
    result: NodeResult
