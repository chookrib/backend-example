import asyncio
import logging
import threading
import time

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/api/debug/fastapi/sync-sync", response_model=None)
def sync_sync(request: Request) -> Result:
    """同步请求中执行同步方法，会从 Starlette 线程池中获取一个可用线程并执行当前函数"""
    print(f"Running in thread: {threading.current_thread().name}")
    time.sleep(10)
    return Result.ok()


# 无法在同步请求中调用异步方法
# @router.get("/api/debug/fastapi/sync-async")
# def sync_async(request: Request) -> Result:
#     """同步请求中执行异步方法"""
#     await asyncio.sleep(10)
#     return Result.ok()

@router.get("/api/debug/fastapi/async-sync", response_model=None)
async def async_sync(request: Request) -> Result:
    """
    异步请求中执行同步方法
    直接在事件循环中调度，不会新开线程
    异步请求中的同步阻塞会阻塞整个事件循环，导致其他请求卡住，这是常见错误
    """
    print(f"Running in thread: {threading.current_thread().name}")
    time.sleep(10)  # 注意，异步请求中的同步阻塞会阻塞整个事件循环，导致其他请求卡住
    return Result.ok()


@router.get("/api/debug/fastapi/async-async", response_model=None)
async def async_async(request: Request) -> Result:
    """异步请求中执行异步方法"""
    print(f"Running in thread: {threading.current_thread().name}")
    await asyncio.sleep(10)
    return Result.ok()
