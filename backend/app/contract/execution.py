from enum import StrEnum
from typing import Annotated, Any, Literal

from pydantic import BaseModel, Field

from app.nodes import NodeType
from app.nodes.http_request.schemas import HttpNodeOutput, HttpNodeParams


class ExecuteStatus(StrEnum):
    SUCCEEDED = "succeeded"
    FAILED = "failed"


class ExecutePayload(BaseModel):
    type: NodeType
    params: HttpNodeParams
    inputs: list[Any] = []


class NodeInput:
    pass


class NodeSuccess(BaseModel):
    status: Literal[ExecuteStatus.SUCCEEDED] = ExecuteStatus.SUCCEEDED
    output: HttpNodeOutput


class NodeError(BaseModel):
    kind: str


class NodeFailure(BaseModel):
    status: Literal[ExecuteStatus.FAILED] = ExecuteStatus.FAILED
    error: NodeError


NodeResult = Annotated[
    NodeSuccess | NodeFailure,
    Field(discriminator="status"),
]
