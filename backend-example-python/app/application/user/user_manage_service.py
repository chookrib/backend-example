from app.application.application_exception import ApplicationException
from app.application.sys.lock import lock_key_constants
from app.application.sys.lock.lock_service import LockService
from app.application.user.repository.user_repository import UserRepository
from app.domain.user.user import User
from app.utility import identifier_utility, value_utility


class UserManageService:
    """用户管理 Service"""

    def __init__(
            self,
            user_repository: UserRepository,
            lock_service: LockService
    ) -> None:
        self.user_repository = user_repository
        self.lock_service = lock_service

    async def set_admin(self, id: str, is_admin: bool) -> None:
        """设置用户管理员状态"""
        user = await self.user_repository.find_by_id(id)
        if user is None:
            raise ApplicationException("用户不存在")

        user.set_admin(is_admin)
        await self.user_repository.update(user)

    async def create_user(self, username: str, password: str, nickname: str, mobile: str, is_admin: bool) -> str:
        """创建用户"""
        async with self.lock_service.lock_async(lock_key_constants.USER):
            user = User.create(
                id=identifier_utility.generate_uuid_v7(),
                username=username,
                password=password,
                nickname=nickname,
                mobile=mobile,
                is_admin=is_admin)

            if await self.user_repository.exists_by_username(user.username):
                raise ApplicationException("用户名已存在")

            if await self.user_repository.exists_by_nickname(user.nickname):
                raise ApplicationException("昵称已存在")

            if not value_utility.is_blank(user.mobile) and await self.user_repository.exists_by_mobile(user.mobile):
                raise ApplicationException("手机号已存在")

            await self.user_repository.insert(user)
            return user.id

    async def update_user(self, id: str, username: str, nickname: str, mobile: str, is_admin: bool) -> None:
        """修改用户"""
        async with self.lock_service.lock_async(lock_key_constants.USER):
            user = await self.user_repository.find_by_id(id)
            if user is None:
                raise ApplicationException("用户不存在")

            username_old = user.username
            nickname_old = user.nickname
            mobile_old = user.mobile

            user.update(
                username=username,
                nickname=nickname,
                mobile=mobile,
                is_admin=is_admin)

            if (user.username.lower() != username_old.lower() and
                    await self.user_repository.exists_by_username(user.username)):
                raise ApplicationException("用户名已存在")

            if (user.nickname.lower() != nickname_old.lower() and
                    await self.user_repository.exists_by_nickname(user.nickname)):
                raise ApplicationException("昵称已存在")

            if (user.mobile.lower() != mobile_old.lower() and not value_utility.is_blank(user.mobile) and
                    await self.user_repository.exists_by_nickname(user.mobile)):
                raise ApplicationException("手机号已存在")

            await self.user_repository.update(user)

    async def delete_user(self, id: str) -> None:
        """删除用户"""
        user = await self.user_repository.find_by_id(id)
        if user is None:
            raise ApplicationException("用户不存在")
        await self.user_repository.delete_by_id(id)
