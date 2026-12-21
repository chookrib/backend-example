import logging
import time

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result
from app.application.sys.lock.lock_exception import LockException
from app.utility import value_utility

logger = logging.getLogger(__name__)
router = APIRouter()

from app.ioc_container import ioc_container
from app.application.test.test_lock_service import TestLockService

test_lock_service: TestLockService = ioc_container.resolve(TestLockService)


@router.get("/api/test/lock/set-count")
def test_lock_set_count(request: Request) -> Result:
    """设置 count"""
    value = value_utility.default_if_none(value_utility.to_int_or_none(request.query_params.get("value")), 1)
    test_lock_service.set_count(value)
    return Result.ok(data={"count": value})


@router.get("/api/test/lock/sync-decrease-count-in-sync")
def test_lock_sync_decrease_count_in_sync() -> Result:
    """
    同步减少 count，不加锁，在同步路由方法中调用，会超减
    并发场景下请求会同时响应
    """
    test_lock_service.sync_decrease_count()
    return Result.ok()


@router.get("/api/test/lock/sync-decrease-count-in-async")
async def test_lock_sync_decrease_count_in_async() -> Result:
    """
    同步减少 count，不加锁，在异步路由方法中调用，不会超减（请求会排队执行，不会并发响应）
    异步路由方法中调用同步方法时，FastAPI 会自动在线程池中运行同步方法，从而避免阻塞事件循环。如果拿到的线程如果是同一个的化，不会超减
    """
    test_lock_service.sync_decrease_count()
    return Result.ok()


@router.get("/api/test/lock/async-decrease-count")
async def test_lock_async_decrease_count() -> Result:
    """异步减少 count，不加锁，会超减"""
    await test_lock_service.async_decrease_count()
    return Result.ok()


@router.get("/api/test/lock/sync-decrease-count-with-async-lock")
async def test_lock_sync_decrease_count_with_async_lock() -> Result:
    """同步减少 count，加异步锁，不会超减（请求会排队执行，不会并发响应）"""
    await test_lock_service.sync_decrease_count_with_async_lock()
    return Result.ok()


@router.get("/api/test/lock/async-decrease-count-with-async-lock")
async def test_lock_async_decrease_count_with_async_lock() -> Result:
    """异步减少 count，加异步锁，不会超减"""
    await test_lock_service.async_decrease_count_with_async_lock()
    return Result.ok()


# ======================================================================================================================

@router.get("/api/test/lock/asyncio-sleep")
async def test_lock_asyncio_sleep() -> Result:
    """异步 asyncio.sleep"""
    await test_lock_service.asyncio_sleep()
    return Result.ok()


@router.get("/api/test/lock/time-sleep")
def test_lock_time_sleep() -> Result:
    """同步 time.sleep，同步调同步不会阻塞"""
    time.sleep(10)
    return Result.ok()


@router.get("/api/test/lock/time-sleep-async")
async def test_lock_time_sleep_async() -> Result:
    """异步 time.sleep，异步调同步会产生阻塞"""
    time.sleep(10)
    return Result.ok()


@router.get("/api/test/lock/now")
def test_lock_now() -> Result:
    """显示当前时间"""
    return Result.ok(data={"now": time.time()})


# ======================================================================================================================


@router.get("/api/test/lock/exception")
async def test_lock_exception() -> None:
    """测试 LockException 异常"""
    raise LockException("测试 LockException 异常")
