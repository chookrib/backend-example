import logging
import time

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result
from app.application.sys.lock.lock_exception import LockException
from app.utility import value_utility

logger = logging.getLogger(__name__)
router = APIRouter()

from app.ioc_config import ioc_container
from app.application.debug.lock_debug_service import LockDebugService

lock_debug_service: LockDebugService = ioc_container.resolve(LockDebugService)


@router.get("/api/debug/lock/set-count", response_model=None)
def set_count(request: Request) -> Result:
    """设置 count"""
    value = value_utility.default_if_none(value_utility.to_int_or_none(request.query_params.get("value")), 1)
    lock_debug_service.set_count(value)
    return Result.ok(data={"count": value})


@router.get("/api/debug/lock/sync_sync_decrease-count", response_model=None)
def sync_sync_decrease_count() -> Result:
    """
    同步减少 count，不加锁，在同步路由方法中调用，会超减
    并发场景下请求会同时响应，会开新线程执行
    """
    lock_debug_service.sync_decrease_count()
    return Result.ok()


@router.get("/api/debug/lock/async-sync-decrease-count", response_model=None)
async def async_sync_decrease_count() -> Result:
    """
    异步请求中同步减少 count，不加锁，在异步路由方法中调用，不会超减（请求被阻塞排队执行，不会并发响应）
    异步路由方法中调用同步方法时，FastAPI 会自动在线程池中运行同步方法，从而避免阻塞事件循环。如果拿到的线程如果是同一个的化，不会超减
    """
    lock_debug_service.sync_decrease_count()
    return Result.ok()


@router.get("/api/debug/lock/async-async-decrease-count", response_model=None)
async def async_async_decrease_count() -> Result:
    """异步减少 count，不加锁，会超减"""
    await lock_debug_service.async_decrease_count()
    return Result.ok()


@router.get("/api/debug/lock/async-async-decrease-count-with-async-lock-sync", response_model=None)
async def async_async_decrease_count_with_async_lock_sync() -> Result:
    """同步减少 count，加异步锁，不会超减（请求会排队执行，不会并发响应）"""
    await lock_debug_service.sync_decrease_count_with_async_lock()
    return Result.ok()


@router.get("/api/debug/lock/async-async-decrease-count-with-async-lock-async", response_model=None)
async def async_async_decrease_count_with_async_lock_async() -> Result:
    """异步减少 count，加异步锁，不会超减"""
    await lock_debug_service.async_decrease_count_with_async_lock()
    return Result.ok()


# ======================================================================================================================

@router.get("/api/debug/lock/exception")
async def exception() -> None:
    raise LockException("抛出 LockException 异常")
