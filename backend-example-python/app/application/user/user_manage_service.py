from app.application.application_exception import ApplicationException
from app.application.sys.lock import lock_key_constants
from app.application.sys.lock.lock_service import LockService
from app.domain.user.user import User
from app.application.user.repository.user_repository import UserRepository
from app.utility import identifier_utility


class UserManageService:
    """用户管理Service"""

    def __init__(self, user_repository: UserRepository, user_unique_specification: UserUniquenessValidator,
                 lock_service: LockService) -> None:
        self.user_repository = user_repository
        self.user_unique_specification = user_unique_specification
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
            user = await User.create(
                id=identifier_utility.generate_uuid_v7(),
                username=username,
                password=password,
                nickname=nickname,
                mobile=mobile,
                is_admin=is_admin,
                user_unique_specification=self.user_unique_specification)

            if not await user_unique_specification.is_username_available(username):
                raise DomainException("用户名已存在")

            if not await user_unique_specification.is_nickname_available(nickname):
                raise DomainException("昵称已存在")

            if not value_utility.is_blank(mobile) and not await user_unique_specification.is_mobile_available(mobile):
                raise DomainException("手机已存在")

            await self.user_repository.insert(user)
            return user.id

    async def update_user(self, id: str, username: str, nickname: str, mobile: str, is_admin: bool) -> None:
        """修改用户"""
        async with self.lock_service.lock_async(lock_key_constants.USER):
            user = await self.user_repository.find_by_id(id)
            if user is None:
                raise ApplicationException("用户不存在")

            await user.update(
                username=username,
                nickname=nickname,
                mobile=mobile,
                is_admin=is_admin,
                user_unique_specification=self.user_unique_specification)

            if (username.lower() != self.username.lower() and
                    not await user_unique_specification.is_username_available(username)):
                raise DomainException("用户名已存在")

            if (nickname.lower() != self.nickname.lower() and
                    not await user_unique_specification.is_nickname_available(nickname)):
                raise DomainException("昵称已存在")

            if (not value_utility.is_blank(mobile) and mobile.lower() != self.mobile.lower() and
                    not await user_unique_specification.is_mobile_available(mobile)):
                raise DomainException("手机已存在")

            await self.user_repository.update(user)

    async def delete_user(self, id: str) -> None:
        """删除用户"""
        return await self.user_repository.delete_by_id(id)
