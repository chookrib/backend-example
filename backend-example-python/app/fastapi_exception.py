import logging

from fastapi import Request, FastAPI
from fastapi.responses import JSONResponse

from app.adapter.driving import result_code_constants
from app.adapter.driving.no_permission_exception import NoPermissionException
from app.adapter.driving.not_login_exception import NotLoginException
from app.adapter.driving.result import Result
from app.application.sys.lock.lock_exception import LockException
from app.utility import json_utility

logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """注册异常处理器"""
    app.add_exception_handler(NotLoginException, not_login_exception_handler)
    app.add_exception_handler(NoPermissionException, no_permission_exception_handler)
    app.add_exception_handler(LockException, lock_exception_handler)


# 异常处理，异常返回的 JSONResponse 不走 FastAPI 的 encoders.jsonable_encoder，需显示处理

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

# FastAPI请求验证错误处理
# async def request_validation_error_handler(request: Request, ex: Exception):
#     return JSONResponse(
#         content=
#         json_utility.custom_jsonable_encoder(
#             Result.error(
#             code=result_code_constants.ERROR_DEFAULT,
#             message=f"RequestValidationError: {str(ex)}"
#             )
#         )
#     )

# async def json_decode_error_handler(request: Request, ex: Exception):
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
# async def exception_handler(request: Request, ex: Exception):
#     return JSONResponse(
#         content=
#         json_utility.custom_jsonable_encoder(
#             Result.error(
#                 code=result_code_constants.ERROR_DEFAULT,
#                 message=f"Exception: {str(ex)}"
#             )
#         )
#     )
