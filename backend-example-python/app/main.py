import logging
import sys
from typing import Any, cast

from app.application.application_config import application_config

# ======================================================================================================================
# 日志格式设置


logging.basicConfig(
    level=logging.INFO,  # 默认日志级别为 WARNING 改为 INFO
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
    # 截断向父 logger 的传播，否则 uvicorn.error 的日志会被 "uvicorn" logger 的 handler 再打一遍
    uvicorn_logger.propagate = False
    uvicorn_logger_handler = logging.StreamHandler(stream=sys.stdout)
    uvicorn_logger_handler.setFormatter(
        logging.Formatter(
            fmt="%(asctime)s - %(levelname)s - " + logger_name + " - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
    )
    uvicorn_logger.addHandler(uvicorn_logger_handler)

# ======================================================================================================================
# FastAPI

import fastapi
from fastapi import FastAPI
from app.fastapi_lifespan import lifespan
from app.fastapi_exception_handler import register_exception_handlers
from app.fastapi_middleware_debug import DebugMiddleware
from app.fastapi_middleware_exception import UnexceptedExceptionMiddleware
from app.utility import json_utility

# 导入 ioc_config 完成容器装配
# 注册路由时如有调用 ioc_config 也会完成装配，此处保险起见先手工导入
# 需要在日志配置代码之后，否则无法打印装配日志
# 添加 noqa 防止 ide 自动优化导入语句时删除
from app.ioc_config import ioc_container  # noqa: F401


def create_app() -> FastAPI:
    # 替换 FastAPI 默认 jsonable_encoder
    # fastapi.encoders.jsonable_encoder = json_utility.custom_jsonable_encoder  # type: ignore
    # fastapi.encoders.jsonable_encoder = cast(Any, json_utility.custom_jsonable_encoder)
    if hasattr(fastapi.routing, "jsonable_encoder"):
        fastapi.routing.jsonable_encoder = cast(Any, json_utility.custom_jsonable_encoder)

    # 创建 FastAPI 实例
    app = FastAPI(
        debug=application_config.is_dev_mode(),
        docs_url=None,  # Swagger UI 文档的路径 /docs
        redoc_url=None,  # ReDoc 文档的路径 /redoc
        openapi_url=None,  # OpenAPI 文档的路径 /openapi.json
        lifespan=lifespan
    )

    register_exception_handlers(app)
    # 最后注册的中间件在最外层，请求先经过它，响应最后经过它
    app.add_middleware(lambda app: DebugMiddleware(app=app))
    # register_catch_all_middleware(app)
    # 最后注册捕捉前面 middleware 抛出的异常
    app.add_middleware(lambda app: UnexceptedExceptionMiddleware(app=app))

    # 配置 FastAPI CORS
    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=["*"],
    #     allow_credentials=True,
    #     allow_methods=["*"],
    #     allow_headers=["*"],
    # )

    return app


app = create_app()

# class UploadStaticFiles(StaticFiles):
#
#     async def get_response(self, path, scope):
#         # print(scope)
#         raise ApplicationException("UploadStaticFiles get_response exception")
#
# app.mount("/upload", UploadStaticFiles(directory="upload"), name="upload")


# ======================================================================================================================
# 注册路由，注意具体路径在前，通配符在后
# 注册路由代码拆分到其他文件会使 pycharm 无法自动识别端点
# 路由文件名不能以 test 开头，否则 pycharm 无法自动识别端点

from app.adapter.driving import well_known_controller
from app.adapter.driving.user import user_controller, user_manage_controller

app.include_router(well_known_controller.router)
app.include_router(user_controller.router)
app.include_router(user_manage_controller.router)

if application_config.is_dev_mode():
    from app.adapter.driving.debug import debug_crypto_controller
    from app.adapter.driving.debug import debug_identifier_controller
    from app.adapter.driving.debug import debug_ioc_controller
    from app.adapter.driving.debug import debug_json_controller
    from app.adapter.driving.debug import debug_lock_controller
    from app.adapter.driving.debug import debug_request_controller
    from app.adapter.driving.debug import debug_response_controller
    from app.adapter.driving.debug import debug_value_controller

    app.include_router(debug_crypto_controller.router)
    app.include_router(debug_identifier_controller.router)
    app.include_router(debug_ioc_controller.router)
    app.include_router(debug_json_controller.router)
    app.include_router(debug_lock_controller.router)
    app.include_router(debug_request_controller.router)
    app.include_router(debug_response_controller.router)
    app.include_router(debug_value_controller.router)
