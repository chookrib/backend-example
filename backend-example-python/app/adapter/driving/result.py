from typing import Any

from app.adapter.driving import result_code_constants


class Result:
    """Controller 返回结果"""

    def __init__(self, code: int, message: str = "", data: Any = None):
        self.code = code
        self.message = message
        self.data = data  # data if data is not None else {}
        self.success = code == result_code_constants.SUCCESS

    # def to_dict(self):
    #     """转换为dict"""
    #     return self.__dict__

    @staticmethod
    def ok(message: str = "", data: Any = None) -> "Result":
        """成功"""
        return Result(code=result_code_constants.SUCCESS, message=message, data=data)

    @staticmethod
    def error(code: int = result_code_constants.ERROR_DEFAULT, message: str = "", data: Any = None) -> "Result":
        """失败"""
        if code == result_code_constants.SUCCESS:
            code = result_code_constants.ERROR_DEFAULT
        return Result(code=code, message=message, data=data)

    # @classmethod
    # def ok(cls, message: str = "", data: Any = None) -> "Result":
    #     """成功"""
    #     return cls(code=result_code_constants.SUCCESS, message=message, data=data)
    #
    # @classmethod
    # def error(cls, code: int = result_code_constants.ERROR_DEFAULT, message: str = "", data: Any = None) -> "Result":
    #     """失败"""
    #     if code == result_code_constants.SUCCESS:
    #         code = result_code_constants.ERROR_DEFAULT
    #     return cls(code=code, message=message, data=data)
