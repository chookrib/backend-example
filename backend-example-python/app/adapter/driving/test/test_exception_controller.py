import logging

from fastapi import APIRouter
from fastapi import HTTPException

from app.adapter.driving.controller_exception import ControllerException
from app.utility import value_utility
from app.utility.utility_exception import UtilityException

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/api/test/exception-wrap")
def test_exception_wrap() -> None:
    """测试异常包裹"""
    try:
        value_utility.require_not_blank("")
    except UtilityException as ex:
        raise ControllerException(ex)


@router.get("/api/test/exception")
def test_exception() -> None:
    """测试异常"""
    try:
        1 / 0
    except Exception as ex:
        raise Exception("测试异常") from ex


@router.get("/api/test/exception/http")
def test_exception_http() -> None:
    """测试异常"""
    raise HTTPException(status_code=500, detail="测试 HTTPException")
