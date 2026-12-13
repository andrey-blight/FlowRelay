from enum import StrEnum
from typing import Annotated, Any, Literal
from uuid import UUID

from pydantic import BaseModel, Field

from app.nodes import NodeType
from app.nodes.http_request.shemas import HttpNodeError, HttpNodeOutput, HttpNodeParams


class ExecuteStatus(StrEnum):
    SUCCESS = "success"
    FAILED = "failed"


class ExecutePayload(BaseModel):
    type: NodeType
    params: HttpNodeParams
    inputs: list[Any] = []


class ExecuteBodyBase(BaseModel):
    run_id: UUID
    node_id: UUID
    attempt_id: int = Field(gt=0)


class ExecuteRequest(ExecuteBodyBase):
    payload: ExecutePayload


class ExecuteSuccessResult(BaseModel):
    status: Literal[ExecuteStatus.SUCCESS] = ExecuteStatus.SUCCESS
    output: HttpNodeOutput


class ExecuteFailedResult(BaseModel):
    status: Literal[ExecuteStatus.FAILED] = ExecuteStatus.FAILED
    error: HttpNodeError


ExecuteResult = Annotated[
    ExecuteSuccessResult | ExecuteFailedResult,
    Field(discriminator="status"),
]


class ExecuteResponse(ExecuteBodyBase):
    result: ExecuteResult
