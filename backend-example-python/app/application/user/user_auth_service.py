from datetime import datetime, timedelta

from app.application.application_config import application_config
from app.application.application_exception import ApplicationException
from app.application.user.repository.user_repository import UserRepository
from app.utility import crypto_utility, value_utility


class UserAuthService:
    """用户认证 Service"""

    def __init__(self, user_repository: UserRepository):
        self.jwt_secret = value_utility.require_not_blank(
            application_config.APP_ACCESS_TOKEN_JWT_SECRET, "APP_ACCESS_TOKEN_JWT_SECRET 配置错误"
        )
        try:
            self.jwt_ttl_minute = value_utility.ttl_to_minutes(application_config.APP_ACCESS_TOKEN_TTL)
        except Exception as ex:
            raise ApplicationException(f"APP_ACCESS_TOKEN_TTL 配置错误") from ex
        self.user_repository = user_repository

    async def login(self, username: str, password: str) -> str:
        """登录，返回 AccessToken"""
        user = await self.user_repository.find_by_username(username)
        if user is None:
            raise ApplicationException("用户不存在")

        if not user.is_password_match(password):
            raise ApplicationException("密码错误")

        return crypto_utility.jwt_encode(
            {"id": user.id},
            self.jwt_secret,
            datetime.now() + timedelta(minutes=self.jwt_ttl_minute),
        )

    def get_login_user_id(self, access_token: str) -> str:
        """根据 AccessToken 获取登录用户 Id"""
        try:
            payload = crypto_utility.jwt_decode(access_token, self.jwt_secret)
            return value_utility.empty_if_none(payload.get("id"))
        except Exception as ex:
            return ""
