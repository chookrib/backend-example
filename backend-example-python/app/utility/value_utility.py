import re
from datetime import datetime, date, time
from decimal import Decimal, ROUND_HALF_UP
from typing import TypeVar

from app.utility.utility_exception import UtilityException

T = TypeVar('T')


def require_non_none(value: T | None, message: str = "值不能为 None") -> T:
    """当值为 None 时抛出指定消息异常，否则返回值"""
    if value is None:
        raise UtilityException(message)
    return value


def default_if_none(value: T | None, default_value: T) -> T:
    """当值为 None 时返回默认值，否则返回值，此方法不判断提供的默认值是否为 null"""
    return default_value if value is None else value


def get_list_value_or_none(lst: list[T] | None, index: int) -> T | None:
    """从列表中按索引取元素，列表为 None 或索引越界时返回 None"""
    if lst is None:
        return None
    try:
        return lst[index]
    except (IndexError, TypeError):
        return None


def get_list_value_or_default(lst: list[T] | None, index: int, default: T) -> T:
    """从列表中按索引取元素，列表为 None 或索引越界时返回默认值"""
    if lst is None:
        return default
    try:
        return lst[index]
    except (IndexError, TypeError):
        return default


# =======================================================================================================================

def is_blank(value: str | None) -> bool:
    """判断字符串是否为 None 或空字符串（包括仅含空格的字符串）"""
    if value is None:
        return True
    return not str(value).strip()


def require_not_blank(value: str | None, message: str = "值不能为空字符串") -> str:
    """当值为 null 或空字符串（包括仅含空格的字符串）时抛出指定消息异常，否则返回字符串值"""
    if value is None or is_blank(value):
        raise UtilityException(message)
    return str(value)


def empty_if_none(value: str | None) -> str:
    """当值为 null 时返回空字符串 ""，否则返回字符串值"""
    if value is None or is_blank(value):
        return ""
    return str(value)


# ======================================================================================================================

# 定义 bool 值范围
BOOL_TRUE = ('true', '1', 't', 'y', 'yes', 'on')
BOOL_FALSE = ('false', '0', 'f', 'n', 'no', 'off')


def to_bool_or_none(value: str | None) -> bool | None:
    """转 bool，失败返回 None"""
    if value is None:
        return None
    # if isinstance(value, bool):
    #     return value
    b = str(value).strip().lower()
    if b in BOOL_TRUE:
        return True
    elif b in BOOL_FALSE:
        return False
    return None


def to_bool_or_throw(value: str | None, message: str | None = None) -> bool:
    """转 bool，失败抛出指定消息异常"""
    b = to_bool_or_none(value)
    if b is None:
        raise UtilityException("无效的 bool 值" if is_blank(message) else message)
    return b


def to_bool_allow_blank_or_throw(value: str | None, message: str | None = None) -> bool | None:
    """转 bool，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_bool_or_throw(value, message)


# ======================================================================================================================

INT_MIN_VALUE = -2147483648
INT_MAX_VALUE = 2147483647


def to_int_or_none(value: str | None) -> int | None:
    """
    转 int，失败返回 None，注意此方法限制范围与主流语言一致，超出范围的值返回 None
    Python 的 int 可以表示任意大的正整数或负整数，只要内存允许
    """
    if value is None:
        return None
    # if isinstance(value, bool):  # bool 是 int 子类，true = 1，此处返回 None 保持与其他语言一致
    #     return None
    # if isinstance(value, float):  # python 会截断 float，此处返回 None 保持与其他语言一致
    #     return None
    # if isinstance(value, int):
    #     if INT_MIN_VALUE <= value <= INT_MAX_VALUE:
    #         return value
    #     else:
    #         return None
    try:
        i = int(value)
        if INT_MIN_VALUE <= i <= INT_MAX_VALUE:
            return i
        else:
            return None
    except Exception as ex:
        return None


def to_int_or_throw(value: str | None, message: str | None = None) -> int:
    """转 int，失败抛出指定消息异常"""
    i = to_int_or_none(value)
    if i is None:
        raise UtilityException("无效的 int 值" if is_blank(message) else message)
    return i


def to_int_allow_blank_or_throw(value: str | None, message: str | None = None) -> int | None:
    """转 int，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_int_or_throw(value, message)


# ======================================================================================================================

LONG_MIN_VALUE = -9223372036854775808
LONG_MAX_VALUE = 9223372036854775807


def to_long_or_none(value: str | None) -> int | None:
    """转 long，失败返回 None，注意此方法限制范围与主流语言一致，超出范围的值返回 None"""
    if value is None:
        return None
    # if isinstance(value, bool):  # bool 是 int 子类，true = 1，此处返回 None 保持与其他语言一致
    #     return None
    # if isinstance(value, float):  # python 会截断 float，此处返回 None 保持与其他语言一致
    #     return None
    # if isinstance(value, int):
    #     if LONG_MIN_VALUE <= value <= LONG_MAX_VALUE:
    #         return value
    #     else:
    #         return None
    try:
        l = int(value)
        if LONG_MIN_VALUE <= l <= LONG_MAX_VALUE:
            return l
        else:
            return None
    except Exception as ex:
        return None


def to_long_or_throw(value: str | None, message: str | None = None) -> int:
    """转 long，失败抛出指定消息异常"""
    l = to_long_or_none(value)
    if l is None:
        raise UtilityException("无效的 long 值" if is_blank(message) else message)
    return l


def to_long_allow_blank_or_throw(value: str | None, message: str | None = None) -> int | None:
    """转 long，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_long_or_throw(value, message)


# ======================================================================================================================

# 定义 decimal 边界值 DECIMAL(28, 8)，满足绝大部分场景
DECIMAL_MIN_VALUE = Decimal("-99999999999999999999.99999999")
DECIMAL_MAX_VALUE = Decimal("99999999999999999999.99999999")
# 定义 decimal 精度模版
DECIMAL_QUANTIZE_EXP = Decimal('0.00000001')


def to_decimal_or_none(value: str | None) -> Decimal | None:
    """转 decimal，失败返回 None"""
    if value is None:
        return None
    # if isinstance(value, Decimal):
    #     d = value.quantize(DECIMAL_QUANTIZE_EXP, rounding=ROUND_HALF_UP)
    #     if DECIMAL_MIN_VALUE <= d <= DECIMAL_MAX_VALUE:
    #         return d
    #     else:
    #         return None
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


def to_decimal_or_throw(value: str | None, message: str | None = None) -> Decimal:
    """转 decimal，失败抛出指定消息异常"""
    d = to_decimal_or_none(value)
    if d is None:
        raise UtilityException("无效的 decimal 值" if is_blank(message) else message)
    return d


def to_decimal_allow_blank_or_throw(value: str | None, message: str | None = None) -> Decimal | None:
    """转 decimal，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_decimal_or_throw(value, message)


# ======================================================================================================================
# datetime

def get_now() -> datetime:
    """获取当前时间，精度秒"""
    return datetime.now().replace(microsecond=0)

def get_now_in_millis() -> datetime:
    """获取当前时间，精度毫秒"""
    now = datetime.now()
    return now.replace(microsecond=(now.microsecond // 1000) * 1000)


def format_datetime(value: datetime) -> str:
    """格式化 datetime，精度秒"""
    return value.strftime("%Y-%m-%d %H:%M:%S")


def format_datetime_with_millis(value: datetime) -> str:
    """格式化 datetime，精度毫秒"""
    return value.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]


DATETIME_FORMATS = [
    "%Y-%m-%d",
    "%Y-%m-%d %H:%M",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M:%S.%f"  # %f 自动处理 1 到 6 位小数
]


def to_datetime_or_none(value: str | None) -> datetime | None:
    """转 datetime，精度秒，失败返回 None"""
    if value is None:
        return None
    # if isinstance(value, datetime):
    #     return value.replace(microsecond=(value.microsecond // 1000) * 1000)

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
            return valid_datetime.replace(microsecond=0)
        except ValueError:
            continue
    return None


def to_datetime_or_throw(value: str | None, message: str | None = None) -> datetime:
    """转 datetime，失败抛出指定消息异常"""
    dt = to_datetime_or_none(value)
    if dt is None:
        raise UtilityException("无效的 datetime 值" if is_blank(message) else message)
    return dt


def to_datetime_allow_blank_or_throw(value: str | None, message: str | None = None) -> datetime | None:
    """转 datetime，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_datetime_or_throw(value, message)

def to_datetime_with_millis_or_none(value: str | None) -> datetime | None:
    """转 datetime，精度毫秒，失败返回 None"""
    if value is None:
        return None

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


def to_datetime_with_millis_or_throw(value: str | None, message: str | None = None) -> datetime:
    """转 datetime，失败抛出指定消息异常"""
    dt = to_datetime_with_millis_or_none(value)
    if dt is None:
        raise UtilityException("无效的 datetime 值" if is_blank(message) else message)
    return dt


def to_datetime_with_millis_allow_blank_or_throw(value: str | None, message: str | None = None) -> datetime | None:
    """转 datetime，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_datetime_with_millis_or_throw(value, message)

# ======================================================================================================================


def format_date(value: date) -> str:
    """格式化 date"""
    return value.strftime("%Y-%m-%d")


def to_date_or_none(value: str | None) -> date | None:
    """转 date ，失败返回 None"""
    if value is None:
        return None
    # if isinstance(value, datetime):     # datetime 继承自 date 需先判断
    #     return value.date()
    # if isinstance(value, date):
    #     return value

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


def to_date_or_throw(value: str | None, message: str | None = None) -> date:
    """转 date，失败抛出指定消息异常"""
    d = to_date_or_none(value)
    if d is None:
        raise UtilityException("无效的 date 值" if is_blank(message) else message)
    return d


def to_date_allow_blank_or_throw(value: str | None, message: str | None = None) -> date | None:
    """转 date，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_date_or_throw(value, message)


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


def to_time_or_none(value: str | None) -> time | None:
    """转 time，精度到秒，失败返回 None"""
    if value is None:
        return None
    # if isinstance(value, time):
    #     return value.replace(microsecond=0)
    # if isinstance(value, datetime):
    #     return value.time().replace(microsecond=0)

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


def to_time_or_throw(value: str | None, message: str | None = None) -> time:
    """转 time，失败抛出指定消息异常"""
    t = to_time_or_none(value)
    if t is None:
        raise UtilityException("无效的 time 值" if is_blank(message) else message)
    return t


def to_time_allow_blank_or_throw(value: str | None, message: str | None = None) -> time | None:
    """转 time，传入值为 None 或空字符串返回 None，否则抛出异常"""
    return None if is_blank(value) else to_time_or_throw(value, message)


# ======================================================================================================================


def ttl_to_minutes(ttl: str | None) -> int:
    """TTL 字符换算成分钟"""
    ttl = empty_if_none(ttl)
    match = re.match(r'^(\d+)([dhm])$', ttl.lower())
    if not match:
        raise UtilityException("TTL 配置错误，值应为 时长（正整数）加时长单位（d/h/m）")

    try:
        num = int(match.group(1))
    except Exception as ex:
        raise UtilityException("TTL 配置错误，时长应为正整数") from ex
    if num < 1:
        raise UtilityException("TTL 配置错误，时长应为正整数（不能为 0）")

    unit = match.group(2)
    match unit:
        case "d":
            minutes = num * 24 * 60
        case "h":
            minutes = num * 60
        case _:
            minutes = num

    if minutes > 365 * 24 * 60:
        raise UtilityException("TTL 配置错误，时长不能超过一年")

    return minutes
