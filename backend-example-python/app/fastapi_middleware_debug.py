import ipaddress
import logging

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response, JSONResponse

from app.adapter.driving import result_code_constants
from app.adapter.driving.result import Result
from app.utility import json_utility

logger = logging.getLogger(__name__)


def _is_loopback(host: str | None) -> bool:
    """是否为回环地址"""
    if not host:
        return False
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


class DebugMiddleware(BaseHTTPMiddleware):
    """调试端点访问中间件，仅允许本机访问，有反向代理/网关时，回环限制会被穿透"""

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        if request.url.path.startswith("/debug/"):
            client_host = request.client.host if request.client else ""
            if not _is_loopback(client_host):
                return JSONResponse(
                    content=
                    json_utility.custom_jsonable_encoder(
                        Result.error(
                            code=result_code_constants.ERROR_DEFAULT,
                            message="Forbidden"
                        )
                    ),
                    status_code=403
                )
        return await call_next(request)
