from datetime import datetime

from pydantic import BaseModel

from app.domain.domain_exception import DomainException
from app.utility import crypto_utility, value_utility


class User(BaseModel):
    """用户 Entity"""

    id: str
    username: str
    password: str       # 加密后的密码
    nickname: str
    mobile: str
    is_admin: bool
    created_at: datetime
    updated_at: datetime | None

    @staticmethod
    def reconstitute(
            id: str,
            username: str,
            password: str,
            nickname: str,
            mobile: str,
            is_admin: bool,
            created_at: datetime,
            updated_at: datetime | None
    ) -> "User":
        """重建"""
        id = value_utility.require_not_blank(id)
        username = value_utility.empty_if_none(username)
        password = value_utility.empty_if_none(password)
        nickname = value_utility.empty_if_none(nickname)
        mobile = value_utility.empty_if_none(mobile)
        created_at = value_utility.require_non_none(created_at)

        return User(
            id=id,
            username=username,
            password=password,
            nickname=nickname,
            mobile=mobile,
            is_admin=is_admin,
            created_at=created_at,
            updated_at=updated_at
        )

    @staticmethod
    def register(
            id: str,
            username: str,
            password: str,
            nickname: str,
    ) -> "User":
        """注册"""
        username = value_utility.require_not_blank(username, "用户名不能为空")
        password = value_utility.require_not_blank(password, "密码不能为空")
        password_hash = crypto_utility.md5_encode(password)      # 仅演示用，可被彩虹表破解
        nickname = value_utility.require_not_blank(nickname, "昵称不能为空")
        created_at = value_utility.get_current_datetime_ms()

        return User(
            id=id,
            username=username,
            password=password_hash,
            nickname=nickname,
            mobile="",
            is_admin=False,
            created_at=created_at,
            updated_at=None
        )

    def is_password_match(self, password: str) -> bool:
        """检查密码是否匹配"""
        if value_utility.is_blank(password):
            return False    # 空密码永远返回否
        return self.password == crypto_utility.md5_encode(password)     # 仅演示用，可被彩虹表破解

    def set_admin(self, is_admin: bool) -> None:
        """设置是否为管理员"""
        self.is_admin = is_admin
        self.updated_at = value_utility.get_current_datetime_ms()

    def change_password(self, old_password: str, new_password: str) -> None:
        """修改密码"""
        old_password = value_utility.require_not_blank(old_password, "旧密码不能为空")
        new_password = value_utility.require_not_blank(new_password, "新密码不能为空")
        if not self.is_password_match(old_password):
            raise DomainException("密码错误")
        password_hash = crypto_utility.md5_encode(new_password)     # 仅演示用，可被彩虹表破解
        updated_at = value_utility.get_current_datetime_ms()

        self.password = password_hash
        self.updated_at = updated_at

    def change_nickname(self, nickname: str) -> None:
        """修改昵称"""
        nickname = value_utility.require_not_blank(nickname, "昵称不能为空")
        updated_at = value_utility.get_current_datetime_ms()

        self.nickname = nickname
        self.updated_at =updated_at

    def change_mobile(self, mobile: str) -> None:
        """修改手机，为空时解绑手机"""
        mobile = value_utility.empty_if_none(mobile)
        updated_at = value_utility.get_current_datetime_ms()

        self.mobile = mobile
        self.updated_at = updated_at

    @staticmethod
    def create(
            id: str,
            username: str,
            password: str,
            nickname: str,
            mobile: str,
            is_admin: bool
    ) -> "User":
        """创建用户"""
        username = value_utility.require_not_blank(username, "用户名不能为空")
        password = value_utility.require_not_blank(password, "密码不能为空")
        password_hash = crypto_utility.md5_encode(password)     # 仅演示用，可被彩虹表破解
        nickname = value_utility.require_not_blank(nickname, "昵称不能为空")
        mobile = value_utility.empty_if_none(mobile)
        created_at = value_utility.get_current_datetime_ms()

        return User(
            id=id,
            username=username,
            password=password_hash,
            nickname=nickname,
            mobile=mobile,
            is_admin=is_admin,
            created_at=created_at,
            updated_at=None
        )

    def update(self, username: str,
                     nickname: str,
                     mobile: str,
                     is_admin: bool
    ) -> None:
        """修改用户"""
        username = value_utility.require_not_blank(username, "用户名不能为空")
        nickname = value_utility.require_not_blank(nickname, "昵称不能为空")
        mobile = value_utility.empty_if_none(mobile)
        updated_at = value_utility.get_current_datetime_ms()

        self.username = username
        self.nickname = nickname
        self.mobile = mobile
        self.is_admin = is_admin
        self.updated_at = updated_at

