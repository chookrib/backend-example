import json
from datetime import datetime, date, time
from decimal import Decimal
from enum import Enum
from typing import Any

from app.utility import value_utility
from app.utility.utility_exception import UtilityException


def serialize(data: Any, message: str = "序列化 JSON 失败") -> str:
    """序列化为 JSON 字符串"""
    try:
        return json.dumps(
            data,
            separators=(',', ':'),  # 分隔符后面不加空格
            ensure_ascii=False  # 中文不转义为 \uXXXX
        )
    except Exception as ex:
        raise UtilityException(message) from ex


def deserialize(data: str, message: str = "反序列化 JSON 失败") -> Any:
    """反序列化 JSON 字符串"""
    if value_utility.is_blank(data):
        return None
    try:
        # json.loads(None) 报错
        # json.loads("") 报错
        return json.loads(data)
    except Exception as ex:
        raise UtilityException(message) from ex


# ======================================================================================================================

def to_camel_case(value: Any) -> str:
    """键名转为 camelCase 风格"""
    # 删除前导下划线
    v = str(value).lstrip("_")  # key 可能不是字符串类型
    if not v:
        return ""
    parts = v.split("_")
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


# 可通过 /api/test/response/json/dict 查看输出结果
def custom_jsonable_encoder(obj, **kwargs):
    """自定义 JSON 序列化转换器"""
    # print(type(obj))

    if obj is None:
        return None

    if isinstance(obj, str):
        return obj

    if isinstance(obj, bool):
        return obj

    if isinstance(obj, int):
        if value_utility.INT_MIN_VALUE <= obj <= value_utility.INT_MAX_VALUE:
            return obj
        else:
            return str(obj)  # long 转字符串，python 中没有 long 类型，这里效果与 java/c# 有区别

    if isinstance(obj, Decimal):
        # return str(obj)
        # return format(obj, ".2f")
        s = format(obj, "f").rstrip("0").rstrip(".")
        return "0" if s in ("", "-0", "+0") else s

    # datetime 继承于 date，故需先处理 datetime
    if isinstance(obj, datetime):
        return obj.strftime("%Y-%m-%d %H:%M:%S")  # 不处理默认为 yyyy-MM-dd hh:mm:ss.ffffff
    if isinstance(obj, date):
        return obj.strftime("%Y-%m-%d")  # 不处理默认为 yyyy-MM-dd
    if isinstance(obj, time):
        return obj.strftime("%H:%M:%S")  # 不处理默认为 hh:mm:ss.ffffff

    if isinstance(obj, Enum):  # 枚举需处理，否则未定义枚举类型的枚举进入 hasattr(obj, "__dict__") 会死循环
        return obj.value

    if isinstance(obj, dict):
        return {to_camel_case(k): custom_jsonable_encoder(v, **kwargs) for k, v in obj.items()}
    if isinstance(obj, list):
        return [custom_jsonable_encoder(item, **kwargs) for item in obj]
    if isinstance(obj, tuple):
        return tuple(custom_jsonable_encoder(item, **kwargs) for item in obj)

    # 处理类，属性名转为 camel 风格
    if hasattr(obj, "__dict__"):
        return {to_camel_case(k): custom_jsonable_encoder(v, **kwargs) for k, v in obj.__dict__.items()}

    return str(obj)
