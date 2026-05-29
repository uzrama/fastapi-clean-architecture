from dishka import Provider, Scope, provide
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.common.interfaces.cache import CacheGatewayProtocol
from src.application.common.interfaces.db import DatabaseGatewayProtocol
from src.application.health.use_cases.check_health import CheckHealthUseCase
from src.bootstrap.config.settings import Settings
from src.infrastructure.cache.gateways.redis import RedisGateway
from src.infrastructure.database.gateways.postgres import PostgresGateway


class HealthProvider(Provider):
    """Provide all dependencies required for the health check feature.

    Handle the initialization of infrastructure gateways and the
    CheckHealthUseCase scenario.
    """

    @provide(scope=Scope.REQUEST)
    def provide_check_health_uc(
        self, settings: Settings, cache_gateway: CacheGatewayProtocol, db_gateway: DatabaseGatewayProtocol
    ) -> CheckHealthUseCase:
        """Provide an instance of CheckHealthUseCase.

        Extract application metadata from settings and inject it along with
        infrastructure gateways into the use case constructor.

        Args:
            settings: The global application settings containing metadata.
            cache_gateway: The protocol implementation for cache checks.
            db_gateway: The protocol implementation for database checks.

        Returns:
            CheckHealthUseCase: An initialized health check scenario ready for execution.

        """
        return CheckHealthUseCase(
            app_name=settings.app_config.name,
            app_version=settings.app_config.version,
            cache_gateway=cache_gateway,
            db_gateway=db_gateway,
        )

    @provide(scope=Scope.REQUEST)
    def get_cache_gateway(self, redis: Redis) -> CacheGatewayProtocol:
        """Provide a cache gateway implementation.

        Initialize the RedisGateway with the provided Redis client to handle
        cache connectivity checks.

        Args:
            redis: The asynchronous Redis client.

        Returns:
            CacheGatewayProtocol: An implementation of the cache gateway interface.

        """
        return RedisGateway(redis)

    @provide(scope=Scope.REQUEST)
    def get_db_gateway(self, session: AsyncSession) -> DatabaseGatewayProtocol:
        """Provide a database gateway implementation.

        Initialize the PostgresGateway with the provided asynchronous session
        to handle database connectivity checks.

        Args:
            session: The asynchronous SQLAlchemy session.

        Returns:
            DatabaseGatewayProtocol: An implementation of the database gateway interface.

        """
        return PostgresGateway(session)
