import logging

from app.application.ext.sms_client import SmsClient

logger = logging.getLogger(__name__)


class SmsClientAdapter(SmsClient):
    """短信 Client 接口 Adapter"""

    async def send_code(self, mobile: str, code: str) -> None:
        logger.info(f"发送手机验证码 {code} 到 {mobile}")
