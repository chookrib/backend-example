import logging
from typing import Callable, Awaitable

from fastapi import FastAPI
from starlette.requests import Request
from starlette.responses import Response, JSONResponse

from app.adapter.adapter_exception import AdapterException
from app.adapter.driving import result_code_constants
from app.adapter.driving.result import Result
from app.application.application_config import application_config
from app.application.application_exception import ApplicationException
from app.domain.domain_exception import DomainException
from app.utility import json_utility
from app.utility.utility_exception import UtilityException

logger = logging.getLogger(__name__)


def register_catch_all_middleware(app: FastAPI) -> None:
    """兜底异常处理，最后注册的中间件在最外层，请求先经过它，响应最后经过它，会捕捉前面 middleware 抛出的异常"""

    @app.middleware("http")
    async def catch_all_exceptions_middleware(request: Request,
                                              call_next: Callable[[Request], Awaitable[Response]]) -> Response:
        try:
            response = await call_next(request)
            # if response.status_code == 404:
            #     return JSONResponse(
            #         content=
            #         json_utility.custom_jsonable_encoder(
            #             Result.error(
            #                 code=result_code_constants.ERROR_DEFAULT,
            #                 message=f"HTTP 404: {request.url.path}"
            #             )
            #         )
            #     )
            # elif response.status_code == 500:
            #     # print(response)
            #     # 读取响应内容
            #     body = b""
            #     async for chunk in response.body_iterator:
            #         body += chunk
            #     return JSONResponse(
            #         content=
            #         json_utility.custom_jsonable_encoder(
            #             Result.error(
            #                 code=result_code_constants.ERROR_DEFAULT,
            #                 message=f"HTTP 500: {body.decode(errors='ignore')}"
            #             )
            #         )
            #     )
            return response
        except Exception as ex:
            if isinstance(ex, (AdapterException, ApplicationException, DomainException, UtilityException)):
                # 自定义异常返回异常信息
                return JSONResponse(
                    content=
                    json_utility.custom_jsonable_encoder(
                        Result.error(
                            code=result_code_constants.ERROR_DEFAULT,
                            message=f"{str(ex)}"
                        )
                    )
                )
            else:
                # 非自定义异常记录日志
                logger.error(f"捕捉到非自定义异常: {str(ex)}", exc_info=True)
                # 非自定义异常返回状态码 500
                if application_config.is_app_env_dev():
                    # 开发环境非自定义异常显示具体信息
                    return JSONResponse(
                        content=
                        json_utility.custom_jsonable_encoder(
                            Result.error(
                                code=result_code_constants.ERROR_DEFAULT,
                                message=f"{str(ex)}"
                            )
                        ),
                        status_code=500
                    )
                else:
                    # 生产环境非自定义异常显示统一出错信息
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
