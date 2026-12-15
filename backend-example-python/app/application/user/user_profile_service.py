import secrets

from app.application.application_exception import ApplicationException
from app.application.sys.lock import lock_key_constants
from app.application.sys.lock.lock_service import LockService
from app.application.ext.sms_gateway import SmsGateway
from app.domain.user.user import User
from app.application.user.repository.user_repository import UserRepository
from app.utility import identifier_utility, value_utility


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

            if not await user_unique_specification.is_username_available(username):
                raise DomainException("用户名已存在")

            if not await user_unique_specification.is_nickname_available(nickname):
                raise DomainException("昵称已存在")

            await self.user_repository.insert(user)
            return user.id

    async def change_password(self, user_id: str, old_password: str, new_password: str) -> None:
        """修改密码"""
        user = await self.user_repository.find_by_id(user_id)
        if user is None:
            raise ApplicationException("用户不存在")

        user.change_password(old_password, new_password)
        await self.user_repository.update(user)

    async def change_nickname(self, user_id: str, nickname: str) -> None:
        """修改昵称"""
        async with self.lock_service.lock_async(lock_key_constants.USER):
            user = await self.user_repository.find_by_id(user_id)
            if user is None:
                raise ApplicationException("用户不存在")

            await user.change_nickname(nickname, self.user_unique_specification)

            if nickname.lower() != self.nickname.lower() and user_unique_specification is not None:
                if not await user_unique_specification.is_nickname_available(nickname):
                    raise DomainException("昵称已存在")


            await self.user_repository.update(user)

    async def send_mobile_code(self, user_id: str) -> None:
        """发送手机验证码"""
        user = await self.user_repository.find_by_id(user_id)
        if user is None:
            raise ApplicationException("用户不存在")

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
        user = await self.user_repository.find_by_id(user_id)
        if user is None:
            raise ApplicationException("用户不存在")

        key = user.id + "_" + mobile
        if self.mobile_code.get(key, "") != code:
            raise ApplicationException("验证码错误")
        await user.change_mobile(mobile, self.user_unique_specification)

        if not await user_unique_specification.is_mobile_available(mobile):
            raise DomainException("手机已存在")

        await self.user_repository.update(user)
        self.mobile_code.pop(key, None)
