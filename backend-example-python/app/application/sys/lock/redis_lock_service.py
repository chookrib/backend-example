import asyncio
import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator

import redis.asyncio as redis
from redis.asyncio.lock import Lock
from redis.exceptions import LockNotOwnedError

from app.application.application_config import application_config
from app.application.application_exception import ApplicationException
from app.application.sys.lock.lock_exception import LockException
from app.application.sys.lock.lock_service import LockService
from app.utility import value_utility

logger = logging.getLogger(__name__)


class RedisLockService(LockService):
    """基于 Redis 实现的锁 Service，适用于多进程或多服务器的分布式环境"""

    lease_time: int = 30  # 锁的租约时间（秒）。锁会自动在这个时间后释放，防止死锁

    def __init__(self) -> None:
        if value_utility.is_blank(application_config.APP_LOCK_REDIS_URL):
            raise ApplicationException("未配置 APP_LOCK_REDIS_URL")

        self.redis = redis.from_url(application_config.APP_LOCK_REDIS_URL)
        self.app_name_escape = application_config.APP_NAME.replace(":", "-")
        self.log_enabled = application_config.is_app_env_dev()

    @asynccontextmanager
    async def lock_async(self, key: str, timeout: float = 10.0) -> AsyncGenerator[None, None]:
        """
        获取一个 redis 锁

        :param key: 锁标识
        :param timeout: 获取锁的超时时间（秒）
        """
        lock_key = f"{self.app_name_escape}:lock:{key}"

        lock: Lock = self.redis.lock(
            name=lock_key,
            timeout=self.lease_time,  # 租约(TTL)秒数。不传 = key 永不过期，持有者崩溃即永久死锁
            sleep=0.2,  # 获取失败后的重试间隔（秒）
            blocking=True,
            blocking_timeout=timeout,
        )

        if not await lock.acquire():
            raise LockException(f"获取 redis 锁 {lock_key} 超时")

        # 看门狗：临界区执行期间定期续租，防止业务跑超租约时锁过期
        watchdog_task = asyncio.create_task(self._watchdog(lock, key))

        if self.log_enabled:
            logger.info(f"获取 redis 锁 {lock_key} 成功")
        try:
            yield
        finally:
            # 先 cancel 看门狗、再 release
            # 避免释放后看门狗还在跑，对已释放的 lock 调 extend 抛 LockNotOwnedError
            watchdog_task.cancel()
            try:
                await lock.release()
                if self.log_enabled:
                    logger.info(f"释放 redis 锁 {key} 成功")
            except LockNotOwnedError:
                # 锁已过期或被他人释放（临界区超过了租约），无需再释放
                logger.warning(f"redis 锁 {key} 已不由本实例持有，跳过释放（租约可能已过期）")
            except Exception as ex:
                # 释放失败（如 Redis 不可用）只记日志，不能替换业务原始异常
                logger.error(f"释放 redis 锁 {key} 失败: {ex}", exc_info=True)

    async def _watchdog(self, lock: Lock, key: str) -> None:
        """
        看门狗：持锁期间定期延长租约，直到临界区结束。
        锁已过期被他人持有、或已被释放时停止续期（extend 内部先比对 token，不会续到别人的锁）
        """
        try:
            while True:
                # 在租约的 1/3 处续期，给网络抖动/事件循环延迟留足余量
                await asyncio.sleep(self.lease_time / 3)
                # replace_ttl=True：把过期时间重置为完整租约，而不是在剩余时间上累加
                renewed = await lock.extend(self.lease_time, replace_ttl=True)
                if renewed and self.log_enabled:
                    logger.info(f"续期 redis 锁 {key}")
                if not renewed:
                    logger.warning(f"redis 锁 {key} 已不由本实例持有，停止续期（租约可能已过期）")
                    break
        except asyncio.CancelledError:
            # 正常路径：临界区结束，被外层 finally 取消
            pass

    async def destroy(self) -> None:
        """关闭 redis 客户端，释放连接池"""
        await self.redis.close()
        if self.log_enabled:
            logger.info("锁服务关闭 redis")

