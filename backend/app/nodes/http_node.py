import json

import httpx
import pydantic
import structlog

logger: structlog.stdlib.BoundLogger = structlog.get_logger()


async def execute_get(client: httpx.AsyncClient, url: str) -> pydantic.JsonValue:
    host = httpx.URL(url).host

    try:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        logger.warning("http_get_timeout", host=host)
        raise
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "http_get_bad_status",
            host=host,
            status_code=exc.response.status_code,
        )
        raise
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        logger.warning(
            "http_get_json_decode_error",
            host=host,
            error_type=type(exc).__name__,
            error=str(exc),
        )
        raise
    except httpx.RequestError as exc:
        logger.warning("http_get_network_error", host=host, error=str(exc))
        raise
