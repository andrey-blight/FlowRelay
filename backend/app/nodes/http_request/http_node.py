import json
from http import HTTPStatus

import httpx
import structlog

from app.nodes.http_request.shemas import (
    HttpNodeError,
    HttpNodeErrorKind,
    HttpNodeOutput,
)
from app.shemas.http_node import (
    ExecuteFailedResult,
    ExecutePayload,
    ExecuteResult,
    ExecuteSuccessResult,
)

logger: structlog.stdlib.BoundLogger = structlog.get_logger()


class HttpRequestNode:
    def __init__(self, client: httpx.AsyncClient) -> None:
        self.client = client

    async def execute(self, payload: ExecutePayload) -> ExecuteResult:
        params = payload.params
        host = params.url.host

        try:
            response = await self.client.get(str(params.url))
            response.raise_for_status()
            return ExecuteSuccessResult(
                output=HttpNodeOutput(
                    status_code=HTTPStatus(response.status_code), body=response.json()
                )
            )
        except httpx.TimeoutException:
            logger.warning("http_get_timeout", host=host)
            return ExecuteFailedResult(error=HttpNodeError(kind=HttpNodeErrorKind.TIMEOUT))
        except httpx.HTTPStatusError as exc:
            logger.warning(
                "http_get_bad_status",
                host=host,
                status_code=exc.response.status_code,
            )
            return ExecuteFailedResult(error=HttpNodeError(kind=HttpNodeErrorKind.BAD_STATUS))

        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            logger.warning(
                "http_get_json_decode_error",
                host=host,
                error_type=type(exc).__name__,
                error=str(exc),
            )
            return ExecuteFailedResult(error=HttpNodeError(kind=HttpNodeErrorKind.DECODE_ERROR))

        except httpx.RequestError as exc:
            logger.warning("http_get_network_error", host=host, error=str(exc))
            return ExecuteFailedResult(error=HttpNodeError(kind=HttpNodeErrorKind.NETWORK_ERROR))
