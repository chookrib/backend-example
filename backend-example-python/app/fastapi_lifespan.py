import logging
import os
import sys
from typing import AsyncIterator

from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager

from app.adapter.driven.sqlite_adapter import SqliteAdapter
from app.application.application_config import application_config, ApplicationConfig
from app.application.application_exception import ApplicationException
from app.application.sys.lock.lock_service import LockService
from app.application.user.repository.user_repository import UserRepository

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """自定义 FastAPI 生命周期管理器"""

    # ioc_config 导入放在文件顶部，会早于日志配置前运行，无法打印调试日志
    # 实际运行在 app.include_router 时就已执行
    from app.ioc_config import ioc_container

    # 服务初始化：先初始化连接池（绑定到当前 loop），再业务初始化（用连接建表）
    await ioc_container.resolve(SqliteAdapter).init()
    await ioc_container.resolve(UserRepository).init()

    # 仅在开发环境打印配置，不记录日志
    if application_config.is_dev_mode():
        # 打印 pydantic_settings
        print(
            # "\033[31m" +
            "pydantic_settings:\n"
            + "\n".join(f"    {key} = {value}" for key, value in application_config.__dict__.items())
            # + "\033[0m"
        )
        # 打印 os.environ
        print(
            # "\033[31m" +
            "os.environ:\n"
            + "\n".join(f"    {key} = {value}" for key, value in os.environ.items())
            # + "\033[0m"
        )

    logger.info(f"应用启动完成: {application_config.APP_NAME} {application_config.APP_ENV}")

    # yield 之前的代码会在 FastAPI 启动前执行
    yield
    # yield 之后的代码会在 FastAPI 关闭前执行

    # 关闭 sqlite 连接池
    await ioc_container.resolve(SqliteAdapter).destroy()

    # 关闭锁服务的 redis 连接
    await ioc_container.resolve(LockService).destroy()
