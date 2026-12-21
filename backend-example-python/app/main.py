from app.application.application_config import application_config

pass

# ======================================================================================================================
# 日志格式设置
import logging
import sys

logging.basicConfig(
    level=logging.INFO,  # 默认日志级别 WARNING
    format="%(asctime)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(stream=sys.stdout),
        # logging.FileHandler("log\log.log", encoding="utf-8", mode="a")
    ]
)
logger = logging.getLogger(__name__)

# 设置 uvicorn 相关的所有日志格式
for logger_name in [
    "uvicorn",
    "uvicorn.access",
    "uvicorn.error",
    # "uvicorn.asgi"
]:
    uvicorn_logger = logging.getLogger(logger_name)
    uvicorn_logger.handlers.clear()
    uvicorn_logger_handler = logging.StreamHandler(stream=sys.stdout)
    uvicorn_logger_handler.setFormatter(
        logging.Formatter(
            fmt="%(asctime)s - %(levelname)s - " + logger_name + " - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
    )
    uvicorn_logger.addHandler(uvicorn_logger_handler)

# ======================================================================================================================
# FastAPI 生命周期、配置及启动

from typing import AsyncIterator
from fastapi.concurrency import asynccontextmanager
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """自定义 FastAPI 生命周期管理器"""

    # 服务初始化
    from app.ioc_container import ioc_container
    from app.application.user.repository.user_repository import UserRepository
    user_repository: UserRepository = ioc_container.resolve(UserRepository)
    await user_repository.init()

    # 仅在开发环境打印配置，不记录日志
    if application_config.is_app_env_dev():
        # 打印 pydantic_settings
        print(
            # "\033[31m" +
            "pydantic_settings:\n"
            + "\n".join(f"    {key} = {value}" for key, value in application_config.__dict__.items())
            # + "\033[0m"
        )
        import os
        # 打印 os.environ
        print(
            # "\033[31m" +
            "os.environ:\n"
            + "\n".join(f"    {key} = {value}" for key, value in os.environ.items())
            # + "\033[0m"
        )

    logger.info(f"应用启动完成: {application_config.APP_NAME}")

    # yield 之前的代码会在 FastAPI 启动前执行
    yield
    # yield 之后的代码会在 FastAPI 关闭前执行

    # 关闭手工实现的 sqlite 池
    from app.adapter.driven.database_adapter import DatabaseAdapter
    await ioc_container.resolve(DatabaseAdapter).close()


# 替换 FastAPI 默认 jsonable_encoder
import fastapi.encoders as encoders
from typing import Any, cast
from app.utility import json_utility

# encoders.jsonable_encoder = json_utility.custom_jsonable_encoder  # type: ignore
encoders.jsonable_encoder = cast(Any, json_utility.custom_jsonable_encoder)

# 创建 FastAPI 实例
app = FastAPI(
    debug=application_config.is_app_env_dev(),
    docs_url=None,  # Swagger UI 文档的路径 /docs
    redoc_url=None,  # ReDoc 文档的路径 /redoc
    openapi_url=None,  # OpenAPI 文档的路径 /openapi.json
    lifespan=lifespan,
)

# 配置 FastAPI CORS
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# ======================================================================================================================
# 异常处理，异常返回的 JSONResponse 不走 FastAPI 的 encoders.jsonable_encoder，需显示处理

from fastapi import Request
from fastapi.responses import JSONResponse
from app.adapter.driving.result import Result
from app.adapter.driving import result_code_constants

from app.adapter.driving.not_login_exception import NotLoginException


@app.exception_handler(NotLoginException)
async def not_login_exception_handler(request: Request, ex: NotLoginException) -> JSONResponse:
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_NOT_LOGIN,
                message=f"未登录"
            )
        )
    )


from app.adapter.driving.no_permission_exception import NoPermissionException


@app.exception_handler(NoPermissionException)
async def no_permission_exception_handler(request: Request, ex: NoPermissionException) -> JSONResponse:
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_DEFAULT,
                message=f"无权限"
            )
        )
    )


from app.application.sys.lock.lock_exception import LockException


@app.exception_handler(LockException)
async def lock_exception_handler(request: Request, ex: LockException) -> JSONResponse:
    logger.error(f"捕捉到 LockException 异常: {str(ex)}", exc_info=True)
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_DEFAULT,
                message=f"系统繁忙，请稍后再试"
            )
        )
    )


# FastAPI请求验证错误处理
# @app.exception_handler(RequestValidationError)
# async def request_validation_error_handler(request: Request, ex: RequestValidationError):
#     return JSONResponse(
#         content=
#         json_utility.custom_jsonable_encoder(
#             Result.error(
#             code=result_code_constants.ERROR_DEFAULT,
#             message=f"RequestValidationError: {str(ex)}"
#             )
#         )
#     )

# @app.exception_handler(JSONDecodeError)
# async def json_decode_error_handler(request: Request, ex: JSONDecodeError):
#     return JSONResponse(
#         content=
#         json_utility.custom_jsonable_encoder(
#             Result.error(
#                 code=result_code_constants.ERROR_DEFAULT,
#                 message=f"JSONDecodeError: {str(ex)}"
#             )
#         )
#     )

# 中间件里的异常不会被 @app.exception_handler 处理，但是会被最后的 catch_all_exceptions_middleware 处理
# @app.exception_handler(Exception)
# async def exception_handler(request: Request, e: Exception):
#     return JSONResponse(
#         content=
#         json_utility.custom_jsonable_encoder(
#             Result.error(
#                 code=result_code_constants.ERROR_DEFAULT,
#                 message=f"Exception: {str(e)}"
#             )
#         )
#     )

from typing import Callable, Awaitable
from fastapi import Response
from app.adapter.adapter_exception import AdapterException
from app.application.application_exception import ApplicationException
from app.domain.domain_exception import DomainException
from app.utility.utility_exception import UtilityException


# 兜底异常处理，最后注册的中间件在最外层，请求先经过它，响应最后经过它，会捕捉前面 middleware 抛出的异常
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

            if application_config.is_app_env_dev():
                # 开发环境非自定义异常显示具体信息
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
                # 生产环境非自定义异常显示统一出错信息
                return JSONResponse(
                    content=
                    json_utility.custom_jsonable_encoder(
                        Result.error(
                            code=result_code_constants.ERROR_DEFAULT,
                            message=f"系统发生错误"
                        )
                    )
                )


# ======================================================================================================================
# 注册路由，注意具体路径在前，通配符在后

from app.adapter.driving import well_known_controller
from app.adapter.driving.test import test_response_json_controller, test_value_controller, test_request_controller, \
    test_identifier_controller, test_lock_controller, test_json_controller, test_exception_controller, \
    test_response_code_controller, test_crypto_controller, test_ioc_controller
from app.adapter.driving.user import user_manage_controller, user_controller

app.include_router(well_known_controller.router)
app.include_router(test_ioc_controller.router)
app.include_router(test_crypto_controller.router)
app.include_router(test_exception_controller.router)
app.include_router(test_identifier_controller.router)
app.include_router(test_json_controller.router)
app.include_router(test_lock_controller.router)
app.include_router(test_request_controller.router)
app.include_router(test_response_code_controller.router)
app.include_router(test_response_json_controller.router)
app.include_router(test_value_controller.router)
app.include_router(user_controller.router)
app.include_router(user_manage_controller.router)

# ======================================================================================================================

if __name__ == "__main__":
    # 启动服务器
    # import uvicorn
    # uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)

    pass
