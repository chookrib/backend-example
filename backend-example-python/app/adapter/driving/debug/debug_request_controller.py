import logging
import threading
import time
import asyncio
from typing import Optional

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/debug/request/body-string", response_model=None)
async def body_string(request: Request) -> Result:
    """调试请求，获取请求体字符串"""
    request_body = await request.body()
    request_string = request_body.decode()
    return Result.ok(data=request_string)


@router.post("/debug/request/body-json", response_model=None)
async def body_json(request: Request) -> Result:
    """调试请求，获取请求体 json"""
    request_json = await request.json()  # 无法解析JSON时报错: "Expecting value: line 1 column 1 (char 0)"
    return Result.ok(data=request_json)


@router.get("/debug/request/param", response_model=None)
async def param(value: str) -> Result:
    """调试请求，获取 value"""
    return Result.ok(data=value)


@router.get("/debug/request/param-default-value", response_model=None)
async def param_default_value(value: str = "default") -> Result:
    """调试请求，获取 value，有默认值"""
    return Result.ok(data=value)


@router.get("/debug/request/param-default-none", response_model=None)
async def param_default_none(value: str | None = None) -> Result:
    """调试请求，获取 value，默认值 None"""
    return Result.ok(data=value)


@router.get("/debug/request/param-optional-int", response_model=None)
async def param_optional_int(value: Optional[int] = None) -> Result:
    """调试请求，获取 value"""
    return Result.ok(data=value)

# ======================================================================================================================

@router.get("/debug/request/path/{number}", response_model=None)
def path_number(number: int) -> Result:
    """
    以下请求会触发 RequestValidationError：
    - /debug/request/path/a  （期望 int，传入字符串）
    - /debug/request/path/     （缺少参数）
    """
    return Result.ok(data=number)

# ======================================================================================================================
# FastAPI 同步/异步 请求执行 同步/异步 方法区别

@router.get("/debug/request/sync-sync", response_model=None)
def sync_sync(request: Request) -> Result:
    """同步请求中执行同步方法，会从 Starlette 线程池中获取一个可用线程并执行当前函数"""
    print(f"Running in thread: {threading.current_thread().name}")
    time.sleep(10)
    return Result.ok()


# 无法在同步请求中调用异步方法
# @router.get("/debug/request/sync-async")
# def sync_async(request: Request) -> Result:
#     """同步请求中执行异步方法"""
#     await asyncio.sleep(10)
#     return Result.ok()

@router.get("/debug/request/async-sync", response_model=None)
async def async_sync(request: Request) -> Result:
    """
    异步请求中执行同步方法
    直接在事件循环中调度，不会新开线程
    异步请求中的同步阻塞会阻塞整个事件循环，导致其他请求卡住，这是常见错误
    """
    print(f"Running in thread: {threading.current_thread().name}")
    time.sleep(10)  # 注意，异步请求中的同步阻塞会阻塞整个事件循环，导致其他请求卡住
    return Result.ok()


@router.get("/debug/request/async-async", response_model=None)
async def async_async(request: Request) -> Result:
    """异步请求中执行异步方法"""
    print(f"Running in thread: {threading.current_thread().name}")
    await asyncio.sleep(10)
    return Result.ok()

