import logging

from fastapi import Request, FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.adapter.adapter_exception import AdapterException
from app.adapter.driving import result_code_constants
from app.adapter.driving.no_permission_exception import NoPermissionException
from app.adapter.driving.not_login_exception import NotLoginException
from app.adapter.driving.result import Result
from app.application.application_exception import ApplicationException
from app.application.sys.lock.lock_exception import LockException
from app.domain.domain_exception import DomainException
from app.utility import json_utility
from app.utility.utility_exception import UtilityException

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """注册异常处理器，最具体匹配优先，与注册顺序无关"""

    # 只处理预期异常，非预期异常使用中间件处理
    app.add_exception_handler(NotLoginException, not_login_exception_handler)
    app.add_exception_handler(NoPermissionException, no_permission_exception_handler)
    app.add_exception_handler(LockException, lock_exception_handler)
    app.add_exception_handler(AdapterException, excepted_exception_handler)
    app.add_exception_handler(ApplicationException, excepted_exception_handler)
    app.add_exception_handler(DomainException, excepted_exception_handler)
    app.add_exception_handler(UtilityException, excepted_exception_handler)

    # FastAPI 的请求验证错误需显式注册
    app.add_exception_handler(RequestValidationError, request_validation_exception_handler)

    # StarletteHTTPException 在 middleware 中需根据响应码处理，或者在此处需显式注册
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)

    # 兜底异常处理器
    # app.add_exception_handler(Exception, unexpected_exception_handler)


# 以下异常处理方法返回的 JSONResponse 不走 FastAPI 的 encoders.jsonable_encoder，需显式处理

async def not_login_exception_handler(request: Request, ex: Exception) -> JSONResponse:
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_NOT_LOGIN,
                message=f"未登录"
            )
        )
    )


async def no_permission_exception_handler(request: Request, ex: Exception) -> JSONResponse:
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_DEFAULT,
                message=f"无权限"
            )
        )
    )


async def lock_exception_handler(request: Request, ex: Exception) -> JSONResponse:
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


async def excepted_exception_handler(request: Request, ex: Exception) -> JSONResponse:
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_DEFAULT,
                message=f"{str(ex)}"
            )
        )
    )

async def request_validation_exception_handler(request: Request, ex: Exception) -> JSONResponse:
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_DEFAULT,
                message=f"{str(ex)}"        # ex.errors
            )
        )
    )


async def http_exception_handler(request: Request, ex: Exception) -> JSONResponse:
    return JSONResponse(
        content=
        json_utility.custom_jsonable_encoder(
            Result.error(
                code=result_code_constants.ERROR_DEFAULT,
                message=f"{str(ex)}"
            )
        ),
        # status_code= ex.status_code if isinstance(ex, StarletteHTTPException) else 200
    )


# # FastAPI 并不能捕获所有未处理的异常，底层 ASGI 服务器（如 Uvicorn）会在异常传播到应用层之前就将其捕获并返回 500
# async def unexpected_exception_handler(request: Request, ex: Exception) -> JSONResponse:
#     # 未预期异常记录日志
#     logger.error(f"捕捉到未预期异常: {str(ex)}", exc_info=True)
#
#     from app.application.application_config import application_config
#     if application_config.is_dev_mode():
#         # 开发模式显示具体信息
#         return JSONResponse(
#             content=
#             json_utility.custom_jsonable_encoder(
#                 Result.error(
#                     code=result_code_constants.ERROR_DEFAULT,
#                     message=f"{str(ex)}"
#                 )
#             )
#         )
#     else:
#         # 非开发模式显示统一错误信息
#         return JSONResponse(
#             content=
#             json_utility.custom_jsonable_encoder(
#                 Result.error(
#                     code=result_code_constants.ERROR_DEFAULT,
#                     message=f"系统发生错误"
#                 )
#             )
#         )
