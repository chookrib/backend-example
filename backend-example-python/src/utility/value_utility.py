import re
from datetime import datetime, date, time
from decimal import Decimal, ROUND_HALF_UP
from typing import Any

from src.utility.utility_exception import UtilityException


def require_non_none(value: Any, message: str = "值不能为 None") -> Any:
    """当值为 None 时抛出指定消息异常，否则返回值"""
    if value is None:
        raise UtilityException(message)
    return value


def default_if_none(value: Any, default_value: Any) -> Any:
    """当值为 None 时返回默认值，否则返回值，此方法不判断提供的默认值是否为 null"""
    if value is None:
        return default_value
    return value


# =======================================================================================================================

def is_blank(value: str | None) -> bool:
    """判断字符串是否为 None 或空字符串（包括仅含空格的字符串）"""
    if value is None:
        return True
    return not str(value).strip()


def require_not_blank(value: str | None, message: str = "值不能为空字符串") -> str:
    """当值为 null 或空字符串（包括仅含空格的字符串）时抛出指定消息异常，否则返回值"""
    if value is None or is_blank(value):
        raise UtilityException(message)
    return value


def empty_if_none(value: str | None) -> str:
    """当值为 null 时返回空字符串 ""，否则返回值"""
    if value is None or is_blank(value):
        return ""
    return value


# ======================================================================================================================

# 定义 bool 值范围
BOOL_TRUE = ('true', '1', 't', 'y', 'yes', 'on')
BOOL_FALSE = ('false', '0', 'f', 'n', 'no', 'off')


def to_bool_or_none(value) -> bool | None:
    """转 bool，失败返回 None"""
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    b = str(value).strip().lower()
    if b in BOOL_TRUE:
        return True
    elif b in BOOL_FALSE:
        return False
    return None


def to_bool_or_default(value, default: bool) -> bool:
    """转 bool，失败返回默认值"""
    b = to_bool_or_none(value)
    if b is not None:
        return b
    return default


def to_bool_or_throw(value, message: str | None = None) -> bool:
    """转 bool，失败抛出指定消息异常"""
    b = to_bool_or_none(value)
    if b is None:
        raise UtilityException("无效的 bool 值" if is_blank(message) else message)
    return b


def to_bool_allow_blank_or_throw(value, message: str | None = None) -> bool | None:
    """转 bool，传入值为 None 或空字符串返回 None，否则抛出异常"""
    if is_blank(value):
        return None
    return to_bool_or_throw(value, message)


# ======================================================================================================================

INT_MIN_VALUE = -2147483648
INT_MAX_VALUE = 2147483647


def to_int_or_none(value) -> int | None:
    """
    转 int，失败返回 None，注意此方法限制范围与主流语言一致，超出范围的值返回 None
    Python 的 int 可以表示任意大的正整数或负整数，只要内存允许
    """
    if value is None:
        return None
    if isinstance(value, bool):  # bool 是 int 子类，true = 1，此处返回 None 保持与其他语言一致
        return None
    if isinstance(value, float):  # python 会截断 float，此处返回 None 保持与其他语言一致
        return None
    if isinstance(value, int):
        if INT_MIN_VALUE <= value <= INT_MAX_VALUE:
            return value
        else:
            return None
    try:
        i = int(value)
        if INT_MIN_VALUE <= i <= INT_MAX_VALUE:
            return i
        else:
            return None
    except Exception as ex:
        return None


def to_int_or_default(value, default: int) -> int:
    """转 int，失败返回默认值"""
    i = to_int_or_none(value)
    if i is not None:
        return i
    if INT_MIN_VALUE <= default <= INT_MAX_VALUE:
        return default
    else:
        raise UtilityException("默认值超出 int 范围")


def to_int_or_throw(value, message: str | None = None) -> int:
    """转 int，失败抛出指定消息异常"""
    i = to_int_or_none(value)
    if i is None:
        raise UtilityException("无效的 int 值" if is_blank(message) else message)
    return i


def to_int_allow_blank_or_throw(value, message: str | None = None) -> int | None:
    """转 int，传入值为 None 或空字符串返回 None，否则抛出异常"""
    if is_blank(value):
        return None
    return to_int_or_throw(value, message)


# ======================================================================================================================

LONG_MIN_VALUE = -9223372036854775808
LONG_MAX_VALUE = 9223372036854775807


def to_long_or_none(value) -> int | None:
    """转 long，失败返回 None，注意此方法限制范围与主流语言一致，超出范围的值返回 None"""
    if value is None:
        return None
    if isinstance(value, bool):  # bool 是 int 子类，true = 1，此处返回 None 保持与其他语言一致
        return None
    if isinstance(value, float):  # python 会截断 float，此处返回 None 保持与其他语言一致
        return None
    if isinstance(value, int):
        if LONG_MIN_VALUE <= value <= LONG_MAX_VALUE:
            return value
        else:
            return None
    try:
        l = int(value)
        if LONG_MIN_VALUE <= l <= LONG_MAX_VALUE:
            return l
        else:
            return None
    except Exception as ex:
        return None


def to_long_or_default(value, default: int) -> int:
    """转 int，失败返回默认值"""
    l = to_long_or_none(value)
    if l is not None:
        return l
    if LONG_MIN_VALUE <= default <= LONG_MAX_VALUE:
        return default
    else:
        raise UtilityException("默认值超出 long 范围")


def to_long_or_throw(value, message: str | None = None) -> int:
    """转 long，失败抛出指定消息异常"""
    l = to_long_or_none(value)
    if l is None:
        raise UtilityException("无效的 long 值" if is_blank(message) else message)
    return l


def to_long_allow_blank_or_throw(value, message: str | None = None) -> int | None:
    """转 long，传入值为 None 或空字符串返回 None，否则抛出异常"""
    if is_blank(value):
        return None
    return to_long_or_throw(value, message)


# ======================================================================================================================

# 定义 decimal 边界值 DECIMAL(28, 8)，满足绝大部分场景
DECIMAL_MIN_VALUE = Decimal("-99999999999999999999.99999999")
DECIMAL_MAX_VALUE = Decimal("99999999999999999999.99999999")
# 定义 decimal 精度模版
DECIMAL_QUANTIZE_EXP = Decimal('0.00000001')


def to_decimal_or_none(value) -> Decimal | None:
    """转 decimal，失败返回 None"""
    if value is None:
        return None
    if isinstance(value, Decimal):
        d = value.quantize(DECIMAL_QUANTIZE_EXP, rounding=ROUND_HALF_UP)
        if DECIMAL_MIN_VALUE <= d <= DECIMAL_MAX_VALUE:
            return d
        else:
            return None
    try:
        # return Decimal(str(value).strip())  # 需要 str()，否则 Decimal 解析有偏差

        d = Decimal(str(value).strip())
        # 规范化小数位（四舍五入）
        d = d.quantize(DECIMAL_QUANTIZE_EXP, rounding=ROUND_HALF_UP)
        # 检查是否超出边界
        if DECIMAL_MIN_VALUE <= d <= DECIMAL_MAX_VALUE:
            return d
        else:
            return None
    except Exception as ex:
        return None


def to_decimal_or_default(value, default: Decimal) -> Decimal:
    """转 decimal，失败返回默认值"""
    d = to_decimal_or_none(value)
    if d is not None:
        return d
    return default


def to_decimal_or_throw(value, message: str | None = None) -> Decimal:
    """转 decimal，失败抛出指定消息异常"""
    d = to_decimal_or_none(value)
    if d is None:
        raise UtilityException("无效的 decimal 值" if is_blank(message) else message)
    return d


def to_decimal_allow_blank_or_throw(value, message: str | None = None) -> Decimal | None:
    """转 decimal，传入值为 None 或空字符串返回 None，否则抛出异常"""
    if is_blank(value):
        return None
    return to_decimal_or_throw(value, message)


# ======================================================================================================================
# datetime 精度统一为毫秒

def get_current_datetime_ms() -> datetime:
    """获取当前时间，精度到毫秒"""
    return datetime.now().replace(microsecond=(datetime.now().microsecond // 1000) * 1000)


def get_current_datetime_sec() -> datetime:
    """获取当前时间，精度到秒"""
    return datetime.now().replace(microsecond=0)


def format_datetime(value: datetime) -> str:
    """格式化 datetime，精度到秒"""
    return value.strftime("%Y-%m-%d %H:%M:%S")


def format_datetime_millisecond(value: datetime) -> str:
    """格式化 datetime，精度到毫秒"""
    return value.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


DATETIME_FORMATS = [
    "%Y-%m-%d",
    "%Y-%m-%d %H:%M",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M:%S.%f"  # %f 自动处理 1 到 6 位小数
]


def to_datetime_or_none(value) -> datetime | None:
    """转 datetime，精度到毫秒，失败返回 None"""
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.replace(microsecond=(value.microsecond // 1000) * 1000)

    # datetime.fromisoformat(str(value).strip())
    # datetime.strptime(str(value).strip(), "%Y-%m-%d %H:%M:%S")

    dt = str(value).strip()

    # 防御性处理：Python最大支持6位，超过6位进行截断
    if '.' in dt:
        main_part, frac_part = dt.split('.', 1)
        if len(frac_part) > 6:
            dt = f"{main_part}.{frac_part[:6]}"

    for format in DATETIME_FORMATS:
        try:
            valid_datetime = datetime.strptime(dt, format)
            return valid_datetime.replace(microsecond=(valid_datetime.microsecond // 1000) * 1000)
        except ValueError:
            continue
    return None


def to_datetime_or_default(value, default: datetime) -> datetime:
    """转 datetime，精度到毫秒，失败返回默认值"""
    dt = to_datetime_or_none(value)
    if dt is not None:
        return dt
    return default.replace(microsecond=(default.microsecond // 1000) * 1000)


def to_datetime_or_throw(value, message: str | None = None) -> datetime:
    """转 datetime，失败抛出指定消息异常"""
    dt = to_datetime_or_none(value)
    if dt is None:
        raise UtilityException("无效的 datetime 值" if is_blank(message) else message)
    return dt


def to_datetime_allow_blank_or_throw(value, message: str | None = None) -> datetime | None:
    """转 datetime，传入值为 None 或空字符串返回 None，否则抛出异常"""
    if is_blank(value):
        return None
    return to_datetime_or_throw(value, message)


# ======================================================================================================================


def format_date(value: date) -> str:
    """格式化 date"""
    return value.strftime("%Y-%m-%d")


def to_date_or_none(value) -> date | None:
    """转 date ，失败返回 None"""
    if value is None:
        return None
    if isinstance(value, date):
        return value
    if isinstance(value, datetime):
        return value.date()

    d = str(value).strip()
    # try:
    #     # if re.match(r"^\d{4}-\d{2}-\d{2}$", d):
    #     #     return datetime.strptime(d, "%Y-%m-%d").date()
    #     # elif re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$", d):
    #     #     return datetime.strptime(d, "%Y-%m-%d %H:%M:%S").date()
    #     # else:
    #     #     return None
    #     return date.fromisoformat(d)
    # except Exception as ex:
    #     try:
    #         return datetime.fromisoformat(d).date()
    #     except Exception as ex:
    #         return None

    if len(d) < 10:
        return None
    try:
        return date.fromisoformat(d[0:10])
    except ValueError:
        return None


def to_date_or_default(value, default: date) -> date:
    """转 date，失败返回默认值"""
    d = to_date_or_none(value)
    if d is not None:
        return d
    return default


def to_date_or_throw(value, message: str | None = None) -> date:
    """转 date，失败抛出指定消息异常"""
    d = to_date_or_none(value)
    if d is None:
        raise UtilityException("无效的 date 值" if is_blank(message) else message)
    return d


def to_date_allow_blank_or_throw(value, message: str | None = None) -> date | None:
    """转 date，传入值为 None 或空字符串返回 None，否则抛出异常"""
    if is_blank(value):
        return None
    return to_date_or_throw(value, message)


# ======================================================================================================================
# time 精度统一为秒

def format_time(value: time) -> str:
    """格式化 time，精度到秒"""
    return value.strftime("%H:%M:%S")


# 定义所有支持的格式
TIME_FORMATS = [
    # 带日期的格式
    "%Y-%m-%d %H:%M",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M:%S.%f",  # %f 支持1-6位小数
    # 不带日期的格式
    "%H:%M",
    "%H:%M:%S",
    "%H:%M:%S.%f"  # %f 支持1-6位小数
]


def to_time_or_none(value) -> time | None:
    """转 time，精度到秒，失败返回 None"""
    if value is None:
        return None
    if isinstance(value, time):
        return value.replace(microsecond=0)
    if isinstance(value, datetime):
        return value.time().replace(microsecond=0)

    t = str(value).strip()
    # try:
    #     # if re.match(r"^\d{2}:\d{2}:\d{2}$", value_str):
    #     #     return datetime.strptime(value_str, "%H:%M:%S").time()
    #     # elif re.match(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$", value_str):
    #     #     return datetime.strptime(value_str, "%Y-%m-%d %H:%M:%S").time()
    #     # else:
    #     #         return None
    #     return time.fromisoformat(value_str)
    # except Exception as ex:
    #     try:
    #         return datetime.fromisoformat(value_str).time()
    #     except Exception as ex:
    #         return None

    # 防御性处理：Python最大支持6位，超过6位进行截断
    if '.' in t:
        main_part, frac_part = t.split('.', 1)
        if len(frac_part) > 6:
            t = f"{main_part}.{frac_part[:6]}"

    for format in TIME_FORMATS:
        try:
            # 尝试解析
            dt = datetime.strptime(t, format)
            return dt.time().replace(microsecond=0)
        except ValueError:
            continue
    return None


def to_time_or_default(value, default: time) -> time:
    """转 time，精度到秒，失败返回默认值"""
    t = to_time_or_none(value)
    if t is not None:
        return t
    return default.replace(microsecond=0)


def to_time_or_throw(value, message: str | None = None) -> time:
    """转 time，失败抛出指定消息异常"""
    t = to_time_or_none(value)
    if t is None:
        raise UtilityException("无效的 time 值" if is_blank(message) else message)
    return t


def to_time_allow_blank_or_throw(value, message: str | None = None) -> time | None:
    """转 time，传入值为 None 或空字符串返回 None，否则抛出异常"""
    if is_blank(value):
        return None
    return to_time_or_throw(value, message)


# ======================================================================================================================


def ttl_to_minute(ttl: str | None) -> int:
    """TTL 字符换算成分钟"""
    ttl = empty_if_none(ttl)
    match = re.match(r'^(\d+)([dhm])$', ttl.lower())
    if not match:
        raise UtilityException("TTL 配置错误，值应为 时长（正整数）加时长单位（d/h/m）")

    try:
        num = int(match.group(1))
    except Exception as ex:
        raise UtilityException("TTL 配置错误，时长应为正整数") from ex

    unit = match.group(2)
    if unit == "d":
        return num * 24 * 60
    if unit == "h":
        return num * 60
    return num
