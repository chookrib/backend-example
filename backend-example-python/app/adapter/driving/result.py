from typing import Any

from pydantic import BaseModel

from app.adapter.driving import result_code_constants


class Result(BaseModel):
    """Controller 返回结果"""
    code: int
    message: str = ""
    data: Any | None = None
    success: bool = False

    @staticmethod
    def ok(message: str = "", data: Any = None) -> "Result":
        """成功"""
        return Result(
            code=result_code_constants.SUCCESS,
            message=message,
            data=data,
            success=True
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
            success=False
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
