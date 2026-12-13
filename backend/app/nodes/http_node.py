import json
from http import HTTPStatus

import httpx
import structlog

from app.nodes.shemas import HttpNodeError, HttpNodeErrorKind, HttpNodeOutput, HttpNodeParams

logger: structlog.stdlib.BoundLogger = structlog.get_logger()


async def execute_get(
    client: httpx.AsyncClient, params: HttpNodeParams
) -> HttpNodeOutput | HttpNodeError:
    host = params.url.host

    try:
        response = await client.get(str(params.url))
        response.raise_for_status()
        return HttpNodeOutput(status_code=HTTPStatus(response.status_code), body=response.json())
    except httpx.TimeoutException:
        logger.warning("http_get_timeout", host=host)
        return HttpNodeError(kind=HttpNodeErrorKind.TIMEOUT)
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "http_get_bad_status",
            host=host,
            status_code=exc.response.status_code,
        )
        return HttpNodeError(kind=HttpNodeErrorKind.BAD_STATUS)

    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        logger.warning(
            "http_get_json_decode_error",
            host=host,
            error_type=type(exc).__name__,
            error=str(exc),
        )
        return HttpNodeError(kind=HttpNodeErrorKind.DECODE_ERROR)

    except httpx.RequestError as exc:
        logger.warning("http_get_network_error", host=host, error=str(exc))
        return HttpNodeError(kind=HttpNodeErrorKind.NETWORK_ERROR)
