import logging
from typing import Optional

from fastapi import APIRouter, Request

from app.adapter.driving.result import Result

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/api/test/request/string")
async def test_request_string(request: Request) -> Result:
    """测试请求，获取请求体字符串"""
    request_body = await request.body()
    request_string = request_body.decode()
    return Result.ok(data=request_string)


@router.post("/api/test/request/json")
async def test_request_json(request: Request) -> Result:
    """测试请求，获取请求体 json"""
    request_json = await request.json()  # 无法解析JSON时报错: "Expecting value: line 1 column 1 (char 0)"
    return Result.ok(data=request_json)


@router.post("/api/test/request/get")
async def test_request_get(request: Request) -> Result:
    """测试请求，获取请求体 json 中的字段"""
    request_json = await request.json()
    test = str(request_json.get("test", "")).strip()
    return Result.ok(data=test)


@router.get("/api/test/request/param")
async def test_request_param(id: str) -> Result:
    """测试请求，获取 id"""
    return Result.ok(data=id)


@router.get("/api/test/request/param-default")
async def test_request_param_default(id: str = "") -> Result:
    """测试请求，获取 id"""
    return Result.ok(data=id)


@router.get("/api/test/request/param-none")
async def test_request_param_none(id: str | None = None) -> Result:
    """测试请求，获取 id"""
    return Result.ok(data=id)


@router.get("/api/test/request/param-optional-int")
async def test_request_param_optional_int(id: Optional[int] = None) -> Result:
    """测试请求，获取 id"""
    return Result.ok(data=id)
