from pydantic import model_validator
from pydantic_settings import BaseSettings

from app.application.application_exception import ApplicationException
from app.utility import value_utility


class ApplicationConfig(BaseSettings):
    """Application Config"""

    model_config = {
        "env_file": ".env",
        # "env_file_encoding": "utf-8",
    }

    APP_NAME: str = ""
    APP_ENV: str = ""

    APP_LOCK_SERVICE: str = "asyncio"
    APP_LOCK_REDIS_URL: str = ""

    APP_ACCESS_TOKEN_JWT_SECRET: str = ""
    APP_ACCESS_TOKEN_TTL: str = ""

    APP_SQLITE_PATH: str = ""

    @model_validator(mode="after")
    def validate_config(self) -> "ApplicationConfig":
        if value_utility.is_blank(self.APP_NAME):
            raise ApplicationException("未配置 APP_NAME")
        if value_utility.is_blank(self.APP_ENV):
            raise ApplicationException("未配置 APP_ENV")

        return self

    def is_dev_mode(self) -> bool:
        """应用运行环境是否为开发环境"""
        return self.APP_ENV.lower() in ["dev", "development", "local"]


application_config: ApplicationConfig = ApplicationConfig()
