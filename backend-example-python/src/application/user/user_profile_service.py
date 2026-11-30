import secrets

from src.application.application_exception import ApplicationException
from src.application.sys.lock import lock_key_constants
from src.application.sys.lock.lock_service import LockService
from src.domain.ext.sms_gateway import SmsGateway
from src.domain.user.user import User
from src.domain.user.user_repository import UserRepository
from src.domain.user.user_uniqueness_validator import UserUniquenessValidator
from src.utility import value_utility, identifier_utility


class UserProfileService:
    """用户资料Service"""

    def __init__(self, user_repository: UserRepository, user_unique_specification: UserUniquenessValidator,
                 sms_gateway: SmsGateway, lock_service: LockService) -> None:
        self.user_repository = user_repository
        self.user_unique_specification = user_unique_specification
        self.sms_gateway = sms_gateway
        self.lock_service = lock_service
        self.mobile_code: dict[str, str] = {}

    async def register(self, username: str, password: str, nickname: str) -> str:
        """注册，仅演示使用，未防止恶意注册"""
        async with self.lock_service.lock_async(lock_key_constants.USER):
            user = await User.register(
                id=identifier_utility.generate_uuid_v7(),
                username=username,
                password=password,
                nickname=nickname,
                user_unique_specification=self.user_unique_specification)
            await self.user_repository.insert(user)
            return user.id

    async def change_password(self, user_id: str, old_password: str, new_password: str) -> None:
        """修改密码"""
        user = await self.user_repository.find_by_id_or_throw(user_id)
        user.change_password(old_password, new_password)
        await self.user_repository.update(user)

    async def change_nickname(self, user_id: str, nickname: str) -> None:
        """修改昵称"""
        async with self.lock_service.lock_async(lock_key_constants.USER):
            user = await self.user_repository.find_by_id_or_throw(user_id)
            await user.change_nickname(nickname, self.user_unique_specification)
            await self.user_repository.update(user)

    async def send_mobile_code(self, user_id: str) -> None:
        """发送手机验证码"""
        user = await self.user_repository.find_by_id_or_throw(user_id)
        if value_utility.is_blank(user.mobile):
            raise ApplicationException("用户未绑定手机，无法发送验证码")

        code = f"{secrets.randbelow(1_000_000):06d}"
        self.mobile_code[user.id + "_" + user.mobile] = code
        await self.sms_gateway.send_code(user.mobile, code)

        # import asyncio
        # asyncio.create_task(self.sms_gateway.send_code(mobile, code))

    async def bind_mobile(self, user_id: str, mobile: str, code: str) -> None:
        """绑定手机"""
        if value_utility.is_blank(code):
            raise ApplicationException("验证码不能为空")
        user = await self.user_repository.find_by_id_or_throw(user_id)
        key = user.id + "_" + mobile
        if self.mobile_code.get(key, "") != code:
            raise ApplicationException("验证码错误")
        await user.change_mobile(mobile, self.user_unique_specification)
        await self.user_repository.update(user)
        self.mobile_code.pop(key, None)
