from abc import ABC, abstractmethod

from app.domain.user.user import User


class UserRepository(ABC):
    """用户 Repository 接口"""

    @abstractmethod
    async def init(self) -> None:
        """初始化"""
        pass

    @abstractmethod
    async def insert(self, entity: User) -> int:
        """插入"""
        pass

    @abstractmethod
    async def update(self, entity: User) -> int:
        """更新"""
        pass

    @abstractmethod
    async def delete_by_id(self, entity_id: str) -> int:
        """根据 id 删除"""
        pass

    @abstractmethod
    async def find_by_id(self, entity_id: str) -> User | None:
        """根据 id 查询，找不到返回 None"""
        pass

    @abstractmethod
    async def find_by_ids(self, entity_ids: list[str]) -> list[User]:
        """根据 id 集合查询"""
        pass

    @abstractmethod
    async def find_by_username(self, username: str) -> User | None:
        """根据用户名查询，找不到返回 None"""
        pass

    # ==================================================================================================================

    @abstractmethod
    async def exists_by_username(self, username: str) -> bool:
        """用户名是否存在"""
        pass

    @abstractmethod
    async def exists_by_nickname(self, nickname: str) -> bool:
        """昵称是否存在"""
        pass

    @abstractmethod
    async def exists_by_mobile(self, mobile: str) -> bool:
        """手机号是否存在"""
        pass

