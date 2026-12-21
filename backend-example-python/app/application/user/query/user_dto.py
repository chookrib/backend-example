from datetime import datetime

from pydantic import BaseModel, model_validator

from app.utility import value_utility


class UserDto(BaseModel):
    """用户 DTO"""

    id: str
    username: str
    nickname: str
    mobile: str
    is_admin: bool
    created_at: datetime
    updated_at: datetime | None

    @model_validator(mode='after')
    def model_validator(self) -> "UserDto":
        self.id = value_utility.require_not_blank(self.id)
        return self
