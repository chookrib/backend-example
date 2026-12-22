import logging

from fastapi import APIRouter
from fastapi import HTTPException

from app.adapter.driving.controller_exception import ControllerException
from app.utility import value_utility
from app.utility.utility_exception import UtilityException

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/api/debug/exception/custom")
def custom() -> None:
    """抛出异常，自定义异常，AdapterException、ApplicationException、DomainException、UtilityException"""
    raise ControllerException("抛出 ControllerException 异常")


@router.get("/api/debug/exception/non-custom")
def non_custom() -> None:
    """抛出异常，非自定义异常"""
    raise Exception("抛出 Exception 异常")


@router.get("/api/debug/exception/http")
def http() -> None:
    """抛出异常"""
    raise HTTPException(status_code=500, detail="抛出 HTTPException 异常")
