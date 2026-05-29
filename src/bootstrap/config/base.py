from typing import ClassVar

from pydantic_settings import BaseSettings, SettingsConfigDict


class EnvSettings(BaseSettings):
    """Base class for environment-based settings.

    Provides common configuration for loading variables from .env files.
    """

    model_config: ClassVar[SettingsConfigDict] = SettingsConfigDict(
        extra="ignore", env_file=".env", env_file_encoding="utf-8"
    )
