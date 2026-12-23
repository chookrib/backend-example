import logging
from typing import Callable, Awaitable

from fastapi import FastAPI
from starlette.requests import Request
from starlette.responses import Response, JSONResponse

from app.adapter.driving import result_code_constants
from app.adapter.driving.result import Result
from app.application.application_config import application_config
from app.utility import json_utility

logger = logging.getLogger(__name__)


def register_catch_all_middleware(app: FastAPI) -> None:
    """兜底异常处理，最后注册的中间件在最外层，请求先经过它，响应最后经过它，会捕捉前面 middleware 抛出的异常"""

    @app.middleware("http")
    async def catch_all_exceptions_middleware(
            request: Request, call_next: Callable[[Request], Awaitable[Response]]
    ) -> Response:
        try:
            return await call_next(request)

            # 以下代码可能破坏 ASGI 流式响应，由 exception_handler 或路由层自行控制
            # response = await call_next(request)
            # # 中间件无法捕捉 HTTPException，FastAPI 内部捕获并已转换为响应
            # # 可在此处根据 response.status_code 来判断处理
            # # 或者注册 HTTPException 类型的 exception_handler
            #
            # # 只拦截 4xx 和 5xx，放行 2xx 和 3xx
            # if 400 <= response.status_code < 600:
            #     # 读取响应内容，某些错误响应可能没有 body
            #     body = b""
            #     async for chunk in response.body_iterator:
            #         body += chunk
            #
            #     # request.url.path
            #     # 统一响应信封
            #     return JSONResponse(
            #         content=
            #         json_utility.custom_jsonable_encoder(
            #             Result.error(
            #                 code=result_code_constants.ERROR_DEFAULT,
            #                 message=f"{body.decode(errors='ignore')}"
            #             )
            #         ),
            #         status_code=response.status_code    # 保留原始状态码或统一改成 500
            #     )
            # else:
            #     return response
        except Exception as ex:
            # 未预期异常记录日志
            logger.error(f"捕捉到未预期异常: {str(ex)}", exc_info=True)

            if application_config.is_dev_mode():
                # 开发模式显示具体信息
                return JSONResponse(
                    content=
                    json_utility.custom_jsonable_encoder(
                        Result.error(
                            code=result_code_constants.ERROR_DEFAULT,
                            message=f"{str(ex)}"
                        )
                    ),
                    status_code=500  # 未预期异常状态码 500
                )
            else:
                # 非开发模式显示统一错误信息
                return JSONResponse(
                    content=
                    json_utility.custom_jsonable_encoder(
                        Result.error(
                            code=result_code_constants.ERROR_DEFAULT,
                            message=f"系统发生错误"
                        )
                    ),
                    status_code=500
                )
