import asyncio
import logging
from collections import defaultdict
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from app.application.application_config import application_config
from app.application.sys.lock.lock_exception import LockException
from app.application.sys.lock.lock_service import LockService

logger = logging.getLogger(__name__)


class AsyncioLockService(LockService):
    """
    基于 asyncio.Lock 实现的锁 Service，单个 Python 进程内有效，适用于单机部署且无多进程的场景
    """

    def __init__(self) -> None:
        # 使用 defaultdict 来为每个新的 key 自动创建一个 asyncio.Lock
        self.locks: defaultdict[str, asyncio.Lock] = defaultdict(asyncio.Lock)
        # 这个锁用于保护对 _locks 字典的并发访问，防止竞态条件
        self.internal_lock = asyncio.Lock()
        self.log_enabled = application_config.is_app_env_dev()

    @asynccontextmanager
    async def lock_async(self, key: str, timeout: float = 10.0) -> AsyncGenerator[None, None]:
        """
        获取一个进程内锁

        :param key: 锁标识
        :param timeout: 获取锁的超时时间（秒）
        """
        async with self.internal_lock:
            resource_lock = self.locks[key]

        # 尝试获取锁，失败则抛出异常退出，不能 release，否则会将已持有此锁的协程的锁释放掉
        try:
            await asyncio.wait_for(resource_lock.acquire(), timeout=timeout)
        except asyncio.TimeoutError as ex:
            raise LockException(f"获取 asyncio 锁 {key} 超时") from ex

        if self.log_enabled:
            logger.info(f"获取 asyncio 锁 {key} 成功")

        # 获取锁成功后，才进入 try...finally 保证释放
        try:
            yield
        finally:
            resource_lock.release()
            if self.log_enabled:
                logger.info(f"释放 asyncio 锁 {key} 成功")

        # try:
        #     await asyncio.wait_for(resource_lock.acquire(), timeout=timeout)
        #     if self.enable_log:
        #         logger.info(f"获取 asyncio 锁 {key} 成功")
        #     yield
        # except asyncio.TimeoutError as ex:
        #     # raise TimeoutError(f"获取 asyncio 锁 {key} 超时")
        #     raise LockException(f"获取 asyncio 锁 {key} 超时") from ex
        # finally:
        #     resource_lock.release()
        #     if self.enable_log:
        #         logger.info(f"释放 asyncio 锁 {key} 成功")

