from pydantic import SecretStr
from sqlalchemy import URL

from src.bootstrap.config.base import EnvSettings


class PostgresConfig(EnvSettings, env_prefix="POSTGRES_"):
    """Configuration for PostgreSQL database connection."""

    host: str
    db: str
    password: SecretStr
    port: int
    user: str
    data: str

    def build_url(self) -> URL:
        """Build a SQLAlchemy URL object for the PostgreSQL connection."""
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.user,
            password=self.password.get_secret_value(),
            host=self.host,
            port=self.port,
            database=self.db,
        )
