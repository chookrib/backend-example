import logging
from typing import Optional

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/api/debug/request/body-string")
async def body_string(request: Request) -> Result:
    """调试请求，获取请求体字符串"""
    request_body = await request.body()
    request_string = request_body.decode()
    return Result.ok(data=request_string)


@router.post("/api/debug/request/body-json")
async def body_json(request: Request) -> Result:
    """调试请求，获取请求体 json"""
    request_json = await request.json()  # 无法解析JSON时报错: "Expecting value: line 1 column 1 (char 0)"
    return Result.ok(data=request_json)


@router.get("/api/debug/request/param")
async def param(value: str) -> Result:
    """调试请求，获取 value"""
    return Result.ok(data=value)


@router.get("/api/debug/request/param-default-value")
async def param_default_value(value: str = "default") -> Result:
    """调试请求，获取 value，有默认值"""
    return Result.ok(data=value)


@router.get("/api/debug/request/param-default-none")
async def param_default_none(value: str | None = None) -> Result:
    """调试请求，获取 value，默认值 None"""
    return Result.ok(data=value)


@router.get("/api/debug/request/param-optional-int")
async def param_optional_int(value: Optional[int] = None) -> Result:
    """调试请求，获取 value"""
    return Result.ok(data=value)
