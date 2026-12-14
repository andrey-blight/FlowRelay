from enum import StrEnum
from http import HTTPMethod, HTTPStatus
from typing import Literal

from pydantic import BaseModel, HttpUrl, JsonValue


class HttpNodeErrorKind(StrEnum):
    TIMEOUT = "timeout"
    BAD_STATUS = "bad_status"
    DECODE_ERROR = "decode_error"
    NETWORK_ERROR = "network_error"


class HttpNodeParams(BaseModel):
    method: Literal[HTTPMethod.GET] = HTTPMethod.GET
    url: HttpUrl


class HttpNodeOutput(BaseModel):
    status_code: HTTPStatus
    body: JsonValue
