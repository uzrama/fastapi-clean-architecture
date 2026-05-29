from src.bootstrap.config.base import EnvSettings


class AlchemyConfig(EnvSettings, env_prefix="ALCHEMY_"):
    """Configuration for SQLAlchemy engine and connection pool."""

    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 25
    max_overflow: int = 25
    pool_timeout: int = 10
    pool_recycle: int = 3600
