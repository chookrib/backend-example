import logging
from typing import Any

from fastapi import APIRouter, HTTPException
from starlette.responses import Response, JSONResponse

from app.adapter.adapter_exception import AdapterException
from app.adapter.driving.result import Result
from app.application.application_exception import ApplicationException
from app.application.sys.lock.lock_exception import LockException
from app.domain.domain_exception import DomainException
from app.utility.utility_exception import UtilityException

logger = logging.getLogger(__name__)
router = APIRouter()


# ======================================================================================================================

@router.get("/debug/response/lock-exception")
def lock_exception() -> None:
    raise LockException("抛出 LockException")


@router.get("/debug/response/adapter-exception")
def adapter_exception() -> None:
    raise AdapterException("抛出 AdapterException")


@router.get("/debug/response/application-exception")
def application_exception() -> None:
    raise ApplicationException("抛出 ApplicationException")


@router.get("/debug/response/domain-exception")
def domain_exception() -> None:
    raise DomainException("抛出 DomainException")


@router.get("/debug/response/utility-exception")
def utility_exception() -> None:
    raise UtilityException("抛出 UtilityException")


@router.get("/debug/response/exception")
def exception() -> None:
    raise Exception("抛出 Exception")


@router.get("/debug/response/value-error")
def value_error() -> None:
    raise ValueError("抛出 ValueError")


# @router.get("/debug/response/sys-exit")
# def sys_exit() -> None:
#     import sys
#     sys.exit()

# ======================================================================================================================


@router.get("/debug/response/http-exception")
def http_exception() -> None:
    """抛出异常"""
    raise HTTPException(status_code=500, detail="抛出 HTTPException")


# ======================================================================================================================

@router.get("/debug/response/http-500")
def http_500() -> Response:
    return Response(status_code=500, content="响应 HTTP 500", media_type="text/plain; charset=utf-8")


@router.get("/debug/response/http-422")
async def http_422(value: str) -> JSONResponse:  # 必填参数，空字符串会触发 422
    # 默认返回格式 {"detail": [{"type": "missing", "loc": ["query", "value"], "msg": "Field required", "input": null}]}
    return JSONResponse(content="")


# ======================================================================================================================

@router.get("/debug/response/dict-result", response_model=None)
def response_dict_result() -> Result:
    """调试响应，dict 响应为 json"""
    # 此处可验证 json_utility.py custom_jsonable_encoder() 转换效果
    return Result.ok(data=debug_data())

@router.get("/debug/response/dict", response_model=None)
def response_dict() -> dict[str, Any]:
    """调试响应，dict 响应为 json"""
    # 此处可验证 json_utility.py custom_jsonable_encoder() 转换效果
    return debug_data()

@router.get("/debug/response/class-result", response_model=None)
def response_class_result() -> Result:
    """调试响应，class 响应为 json"""
    return Result.ok(data=ResponseDebugClass())


# ======================================================================================================================
# 以下为用于 JSON 转换调试的数据定义
from datetime import datetime, date, time
from decimal import Decimal
from enum import Enum
from pydantic import BaseModel


class ResponseDebugEnum(int, Enum):
    """调试用枚举"""
    ENUM_1 = 1
    ENUM_2 = 2
    ENUM_3 = 3


# class ResponseDebugClass():
class ResponseDebugClass(BaseModel):
    """调试用 class"""
    c_none: None = None
    c_str_empty: str = ""
    c_str_debug: str = "debug"
    c_true: bool = True
    c_false: bool = False
    # int 大小没有限制
    c_int_zero: int = 0
    c_int32_min: int = -2 ** 31  # -2147483648
    c_int32_max: int = 2 ** 31 - 1  # 2147483647
    c_int64_min: int = -2 ** 63  # -9223372036854775808
    c_int64_max: int = 2 ** 63 - 1  # 9223372036854775807   sys.maxsize
    # Decimal 大小没有限制
    c_decimal_zero: Decimal = Decimal('0')
    c_decimal: Decimal = Decimal("12.34")
    c_datetime_now: datetime = datetime.now()
    c_datetime_min: datetime = datetime.min  # 0001-01-01 00:00:00
    c_datetime_max: datetime = datetime.max  # 9999-12-31 23:59:59.999999
    c_date_today: date = date.today()
    c_date_min: date = date.min  # 0001-01-01
    c_date_max: date = date.max  # 9999-12-31
    c_time_now: time = datetime.now().time()
    c_time_min: time = time.min  # 00:00:00
    c_time_max: time = time.max  # 23:59:59.999999
    c_enum: ResponseDebugEnum = ResponseDebugEnum.ENUM_1


def debug_data() -> dict[str, Any]:
    """生成调试数据 dict"""

    def _debug_data() -> dict[str, Any]:
        return {
            "none": None,
            "str_empty": "",
            "str_english": "english",
            "str_chinese": "中文",
            "true": True,
            "false": False,
            "int_zero": 0,
            "int_32_min": -2 ** 31,
            "int_32_max": 2 ** 31 - 1,
            "int_64_min": -2 ** 63,
            "int_64_max": 2 ** 63 - 1,
            "decimal_zero": Decimal("0"),
            "decimal": Decimal("12.34"),
            "datetime_now": datetime.now(),
            "datetime_min": datetime.min,
            "datetime_max": datetime.max,
            "date_today": date.today(),
            "date_min": date.min,
            "date_max": date.max,
            "time_now": datetime.now().time(),
            "time_min": time.min,
            "time_max": time.max,
            "enum": ResponseDebugEnum.ENUM_2,
        }

    return {
        "none": None,
        "str_empty": "",
        "str_english": "english",
        "str_chinese": "中文",
        "true": True,
        "false": False,
        "int_zero": 0,
        "int_32_min": -2 ** 31,
        "int_32_max": 2 ** 31 - 1,
        "int_64_min": -2 ** 63,
        "int_64_max": 2 ** 63 - 1,
        "decimal_zero": Decimal("0"),
        "decimal": Decimal("12.34"),
        "datetime_now": datetime.now(),
        "datetime_min": datetime.min,
        "datetime_max": datetime.max,
        "date_today": date.today(),
        "date_min": date.min,
        "date_max": date.max,
        "time_now": datetime.now().time(),
        "time_min": time.min,
        "time_max": time.max,
        "enum": ResponseDebugEnum.ENUM_3,

        "data": _debug_data(),
        "dict": {"a": _debug_data(), "b": _debug_data()},
        "list": [_debug_data(), _debug_data()],
        "tuple": (_debug_data(), _debug_data()),

        "class": ResponseDebugClass(),
        "classDict": {"a": ResponseDebugClass(), "b": ResponseDebugClass()},
        "classList": [ResponseDebugClass(), ResponseDebugClass()],
        "classTuple": (ResponseDebugClass(), ResponseDebugClass()),
    }

# print(
#     json_utility.deserialize(
#         debug_data(),
#         default=custom_jsonable_encoder,
#         # default=str,
#         indent=4,
#         ensure_ascii=False
#     )
# )
