from abc import ABC, abstractmethod


class SmsClient(ABC):
    """短信 Client 接口"""

    @abstractmethod
    async def send_code(self, mobile: str, code: str) -> None:
        """发送验证码"""
        pass
