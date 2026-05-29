from collections.abc import AsyncIterable

from dishka import Provider, Scope, provide
from redis.asyncio import Redis

from src.bootstrap.config.settings import Settings


class CacheProvider(Provider):
    """Provide cache infrastructure dependencies.

    Initialize and manage the lifecycle of cache clients, such as Redis,
    ensuring proper connection handling and resource cleanup across
    the application.
    """

    @provide(scope=Scope.APP)
    async def provide_redis(self, settings: Settings) -> AsyncIterable[Redis]:
        """Initialize and provide an asynchronous Redis client.

        Configure the Redis client using application settings, manage its
        connection lifecycle, and ensure the connection is gracefully closed
        during the application shutdown phase.

        Args:
            settings: The global application settings containing Redis
                connection parameters and credentials.

        Yields:
            AsyncIterable[Redis]: An active and configured Redis client instance.

        """
        client = Redis(
            host=settings.redis.host,
            port=settings.redis.port,
            password=settings.redis.password.get_secret_value(),
            decode_responses=True,
        )
        yield client
        await client.aclose()
