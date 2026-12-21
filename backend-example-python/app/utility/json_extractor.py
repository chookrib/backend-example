from datetime import datetime, date, time
from decimal import Decimal
from typing import Any

from app.utility import json_utility, value_utility
from app.utility.utility_exception import UtilityException


class JsonExtractor:
    """JSON Extractor"""

    def __init__(self, json_string: str):
        self.root_node = json_utility.deserialize(json_string)

    def get_node(self, name_arg: str | list[str]) -> Any:
        """获取节点，失败返回 None，支持单级路径和多级路径"""
        names: list[str] = []
        if isinstance(name_arg, str) and not value_utility.is_blank(name_arg):
            names = [name_arg]
        elif isinstance(name_arg, list):
            names = [str(s) for s in name_arg if not value_utility.is_blank(s)]
        else:
            return None

        if len(names) == 0:
            return None

        node = self.root_node

        # for name in names:
        #     if not hasattr(node, "get"):
        #         return None
        #     node = node.get(name)
        #     if node is None:
        #         return None

        for name in names:
            if not isinstance(node, dict):
                return None
            if name not in node:
                return None
            node = node[name]

        return node

    def get_node_or_throw(self, name_arg: str | list[str], message: str | None = None) -> Any:
        """获取节点，失败抛出指定消息异常，支持单级路径和多级路径"""
        node = self.get_node(name_arg)
        if node is None:
            raise UtilityException(
                f"JSON 中 {name_arg if isinstance(name_arg, str) else ".".join(name_arg)} 不存在"
                if value_utility.is_blank(message) else message
            )
        return node

    # =================================================================================================================

    def get_string_or_none(self, name_arg: str | list[str]) -> str | None:
        """获取字符串值，失败返回 None，支持单级路径和多级路径"""
        node = self.get_node(name_arg)
        if node is None:
            return None
        elif isinstance(node, (str, int, float, bool)):
            return str(node)
        else:
            try:
                return json_utility.serialize(node)
            except Exception as ex:
                return None

    def get_string_or_empty(self, name_arg: str | list[str]) -> str:
        """获取字符串值，失败返回空字符串，支持单级路径和多级路径"""
        return value_utility.empty_if_none(self.get_string_or_none(name_arg))

    def get_not_blank_string_or_throw(self, name_arg: str | list[str], message: str | None = None) -> str:
        """获取字符串值，如果为空字符串抛出指定消息异常，支持单级路径和多级路径"""
        value = self.get_string_or_empty(name_arg)
        if value_utility.is_blank(value):
            raise UtilityException(
                f"JSON 中 {name_arg if isinstance(name_arg, str) else ".".join(name_arg)} 为空字符串"
                if value_utility.is_blank(message) else message
            )
        return value

    # =================================================================================================================

    def get_string_list(self, name_arg: str | list[str]) -> list[str]:
        """获取字符串列表，多级路径以 . 拼接"""
        value = self.get_node(name_arg)
        if value is not None and isinstance(value, list):
            return [str(v).strip() for v in value]
        return []

    # =================================================================================================================

    def get_bool_or_none(self, name_arg: str | list[str]) -> bool | None:
        return value_utility.to_bool_or_none(self.get_string_or_empty(name_arg))

    def get_bool_or_throw(self, name_arg: str | list[str], message: str | None = None) -> bool:
        return value_utility.to_bool_or_throw(self.get_string_or_empty(name_arg), message)

    def get_bool_allow_blank_or_throw(self, name_arg: str | list[str], message: str | None = None) -> bool | None:
        return value_utility.to_bool_allow_blank_or_throw(self.get_string_or_empty(name_arg), message)

    # =================================================================================================================

    def get_int_or_none(self, name_arg: str | list[str]) -> int | None:
        return value_utility.to_int_or_none(self.get_string_or_empty(name_arg))

    def get_int_or_throw(self, name_arg: str | list[str], message: str | None = None) -> int:
        return value_utility.to_int_or_throw(self.get_string_or_empty(name_arg), message)

    def get_int_allow_blank_or_throw(self, name_arg: str | list[str], message: str | None = None) -> int | None:
        return value_utility.to_int_allow_blank_or_throw(self.get_string_or_empty(name_arg), message)

    # =================================================================================================================

    def get_long_or_none(self, name_arg: str | list[str]) -> int | None:
        return value_utility.to_long_or_none(self.get_string_or_empty(name_arg))

    def get_long_or_throw(self, name_arg: str | list[str], message: str | None = None) -> int:
        return value_utility.to_long_or_throw(self.get_string_or_empty(name_arg), message)

    def get_long_allow_blank_or_throw(self, name_arg: str | list[str], message: str | None = None) -> int | None:
        return value_utility.to_long_allow_blank_or_throw(self.get_string_or_empty(name_arg), message)

    # =================================================================================================================

    def get_decimal_or_none(self, name_arg: str | list[str]) -> Decimal | None:
        return value_utility.to_decimal_or_none(self.get_string_or_empty(name_arg))

    def get_decimal_or_throw(self, name_arg: str | list[str], message: str | None = None) -> Decimal:
        return value_utility.to_decimal_or_throw(self.get_string_or_empty(name_arg), message)

    def get_decimal_allow_blank_or_throw(self, name_arg: str | list[str], message: str | None = None) -> Decimal | None:
        return value_utility.to_decimal_allow_blank_or_throw(self.get_string_or_empty(name_arg), message)

    # =================================================================================================================

    def get_datetime_or_none(self, name_arg: str | list[str]) -> datetime | None:
        return value_utility.to_datetime_or_none(self.get_string_or_empty(name_arg))

    def get_datetime_or_throw(self, name_arg: str | list[str], message: str | None = None) -> datetime:
        return value_utility.to_datetime_or_throw(self.get_string_or_empty(name_arg), message)

    def get_datetime_allow_blank_or_throw(
            self, name_arg: str | list[str], message: str | None = None
    ) -> datetime | None:
        return value_utility.to_datetime_allow_blank_or_throw(self.get_string_or_empty(name_arg), message)

    # =================================================================================================================

    def get_date_or_none(self, name_arg: str | list[str]) -> date | None:
        return value_utility.to_date_or_none(self.get_string_or_empty(name_arg))

    def get_date_or_throw(self, name_arg: str | list[str], message: str | None = None) -> date:
        return value_utility.to_date_or_throw(self.get_string_or_empty(name_arg), message)

    def get_date_allow_blank_or_throw(
            self, name_arg: str | list[str], message: str | None = None
    ) -> date | None:
        return value_utility.to_date_allow_blank_or_throw(self.get_string_or_empty(name_arg), message)

    # =================================================================================================================

    def get_time_or_none(self, name_arg: str | list[str]) -> time | None:
        return value_utility.to_time_or_none(self.get_string_or_empty(name_arg))

    def get_time_or_throw(self, name_arg: str | list[str], message: str | None = None) -> time:
        return value_utility.to_time_or_throw(self.get_string_or_empty(name_arg), message)

    def get_time_allow_blank_or_throw(
            self, name_arg: str | list[str], message: str | None = None
    ) -> time | None:
        return value_utility.to_time_allow_blank_or_throw(self.get_string_or_empty(name_arg), message)
