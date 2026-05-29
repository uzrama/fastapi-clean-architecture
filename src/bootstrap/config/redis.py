from pydantic import SecretStr

from src.bootstrap.config.base import EnvSettings


class RedisConfig(EnvSettings, env_prefix="REDIS_"):
    """Configuration for Redis connection."""

    host: str
    password: SecretStr
    port: int
    db: int

    def build_url(self) -> str:
        """Build a connection string for the Redis client."""
        return f"redis://:{self.password.get_secret_value()}@{self.host}:{self.port}/{self.db}"
