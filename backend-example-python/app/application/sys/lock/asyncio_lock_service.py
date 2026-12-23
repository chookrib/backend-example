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
        self.is_dev_mode = application_config.is_dev_mode()

    @asynccontextmanager
    async def lock_async(self, key: str, timeout: float = 10.0) -> AsyncGenerator[None, None]:
        """
        获取一个进程内锁

        :param key: 锁标识
        :param timeout: 获取锁的超时时间（秒）
        """
        async with self.internal_lock:
            resource_lock = self.locks[key]

        # 授予标志：记录 acquire() 是否真正执行完成（拿到锁）。
        # wait_for 超时与"锁恰好授予"可能同时发生：
        # 此时内层协程已执行完 acquire()（锁事实上已归本方持有），
        # 但 wait_for 仍抛 TimeoutError。
        # 若按 TimeoutError 直接放弃而不 release，锁的授予就丢了：
        # 排队中的后续等待者将永久阻塞（见类注释/审查记录）。
        acquired = False

        async def _acquire() -> None:
            nonlocal acquired
            await resource_lock.acquire()
            # 授予生效：紧接同步置位，中间没有 await，不会被取消插入
            acquired = True

        # 尝试获取锁，失败则抛出异常退出，不能 release，否则会将已持有此锁的协程的锁释放掉
        timeout_ex: asyncio.TimeoutError | None = None
        try:
            await asyncio.wait_for(_acquire(), timeout=timeout)
        except asyncio.TimeoutError as ex:
            # raise LockException(f"获取 asyncio 锁 {key} 超时") from ex
            # 不在此处下结论：拿到锁的授予可能恰好先于超时完成，以 acquired 为准
            timeout_ex = ex

        if not acquired:
            raise LockException(f"获取 asyncio 锁 {key} 超时") from timeout_ex

        if self.is_dev_mode:
            logger.info(f"获取 asyncio 锁 {key} 成功")

        # 获取锁成功后，才进入 try...finally 保证释放
        try:
            yield
        finally:
            resource_lock.release()
            if self.is_dev_mode:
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

