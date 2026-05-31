from pydantic import BaseModel, Field

from src.bootstrap.config.alchemy import AlchemyConfig
from src.bootstrap.config.app import AppConfig
from src.bootstrap.config.postgres import PostgresConfig
from src.bootstrap.config.redis import RedisConfig


class Settings(BaseModel):
    """Main application configuration settings.

    Aggregates database and external service configurations.
    """

    app_config: AppConfig = Field(default_factory=AppConfig)
    alchemy: AlchemyConfig = Field(default_factory=AlchemyConfig)
    redis: RedisConfig = Field(default_factory=RedisConfig)
    postgres: PostgresConfig = Field(default_factory=PostgresConfig)
