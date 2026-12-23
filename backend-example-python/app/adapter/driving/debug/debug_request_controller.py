import logging
from typing import Optional

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/api/debug/request/body-string", response_model=None)
async def body_string(request: Request) -> Result:
    """调试请求，获取请求体字符串"""
    request_body = await request.body()
    request_string = request_body.decode()
    return Result.ok(data=request_string)


@router.post("/api/debug/request/body-json", response_model=None)
async def body_json(request: Request) -> Result:
    """调试请求，获取请求体 json"""
    request_json = await request.json()  # 无法解析JSON时报错: "Expecting value: line 1 column 1 (char 0)"
    return Result.ok(data=request_json)


@router.get("/api/debug/request/param", response_model=None)
async def param(value: str) -> Result:
    """调试请求，获取 value"""
    return Result.ok(data=value)


@router.get("/api/debug/request/param-default-value", response_model=None)
async def param_default_value(value: str = "default") -> Result:
    """调试请求，获取 value，有默认值"""
    return Result.ok(data=value)


@router.get("/api/debug/request/param-default-none", response_model=None)
async def param_default_none(value: str | None = None) -> Result:
    """调试请求，获取 value，默认值 None"""
    return Result.ok(data=value)


@router.get("/api/debug/request/param-optional-int", response_model=None)
async def param_optional_int(value: Optional[int] = None) -> Result:
    """调试请求，获取 value"""
    return Result.ok(data=value)

# ======================================================================================================================

@router.get("/api/debug/request/path/{number}", response_model=None)
def path_number(number: int) -> Result:
    """
    以下请求会触发 RequestValidationError：
    - /api/debug/request/path/a  （期望 int，传入字符串）
    - /api/debug/request/path/     （缺少参数）
    """
    return Result.ok(data=number)

