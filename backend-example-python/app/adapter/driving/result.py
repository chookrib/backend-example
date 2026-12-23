from typing import Any

from app.adapter.driving import result_code_constants


# from pydantic import BaseModel


# class Result(BaseModel):
class Result:
    """Controller 返回结果"""

    # code: int
    # message: str = ""
    # data: Any | None = None
    # success: bool = False

    def __init__(self, code: int, message: str = "", data: Any = None):
        self.code = code
        self.message = message
        self.data = data  # data if data is not None else {}
        self.success = code == result_code_constants.SUCCESS

    @staticmethod
    def ok(message: str = "", data: Any = None) -> "Result":
        """成功"""
        return Result(
            code=result_code_constants.SUCCESS,
            message=message,
            data=data,
            # success=True
        )

    @staticmethod
    def error(code: int = result_code_constants.ERROR_DEFAULT, message: str = "", data: Any = None) -> "Result":
        """失败"""
        if code == result_code_constants.SUCCESS:
            code = result_code_constants.ERROR_DEFAULT
        return Result(
            code=code,
            message=message,
            data=data,
            # success=False
        )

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
