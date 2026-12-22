import secrets

from app.application.application_exception import ApplicationException
from app.application.ext.sms_client import SmsClient
from app.application.sys.lock import lock_key_constants
from app.application.sys.lock.lock_service import LockService
from app.application.user.repository.user_repository import UserRepository
from app.domain.user.user import User
from app.utility import identifier_utility, value_utility


class UserProfileService:
    """用户资料 Service"""

    def __init__(
            self,
            user_repository: UserRepository,
            sms_client: SmsClient,
            lock_service: LockService
    ) -> None:
        self.user_repository = user_repository
        self.sms_client = sms_client
        self.lock_service = lock_service
        self.mobile_code: dict[str, str] = {}

    async def register(self, username: str, password: str, nickname: str) -> str:
        """注册，仅演示使用，未防止恶意注册"""
        async with self.lock_service.lock_async(lock_key_constants.USER):
            user = User.register(
                id=identifier_utility.generate_uuid_v7(),
                username=username,
                password=password,
                nickname=nickname)

            if await self.user_repository.exists_by_username(username):
                raise ApplicationException("用户名已存在")

            if await self.user_repository.exists_by_nickname(nickname):
                raise ApplicationException("昵称已存在")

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

            nickname_old = user.nickname
            user.change_nickname(nickname)

            if (user.nickname.lower() != nickname_old.lower() and
                    await self.user_repository.exists_by_nickname(nickname)):
                raise ApplicationException("昵称已存在")

            await self.user_repository.update(user)

    async def send_mobile_code(self, user_id: str, mobile: str) -> None:
        """发送手机验证码"""
        mobile = value_utility.require_not_blank(mobile, "手机号码不能为空")

        user = await self.user_repository.find_by_id(user_id)
        if user is None:
            raise ApplicationException("用户不存在")

        code = f"{secrets.randbelow(1_000_000):06d}"
        self.mobile_code[user.id + "_" + mobile] = code
        await self.sms_client.send_code(mobile, code)

        # import asyncio
        # asyncio.create_task(self.sms_client.send_code(mobile, code))

    async def bind_mobile(self, user_id: str, mobile: str, code: str) -> None:
        """绑定手机"""
        mobile = value_utility.require_not_blank(mobile, "手机号码不能为空")
        code = value_utility.require_not_blank(code, "验证码不能为空")

        user = await self.user_repository.find_by_id(user_id)
        if user is None:
            raise ApplicationException("用户不存在")

        key = user.id + "_" + mobile
        if self.mobile_code.get(key, "") != code:
            raise ApplicationException("验证码错误")

        if user.mobile.lower() == mobile.lower():
            return

        async with self.lock_service.lock_async(lock_key_constants.USER):
            user.change_mobile(mobile)
            if await self.user_repository.exists_by_mobile(mobile):
                raise ApplicationException("手机号已存在")

            await self.user_repository.update(user)

        self.mobile_code.pop(key, None)

    async def unbind_mobile(self, user_id: str) -> None:
        """解绑手机"""
        user = await self.user_repository.find_by_id(user_id)
        if user is None:
            raise ApplicationException("用户不存在")

        user.change_mobile("")
        await self.user_repository.update(user)
