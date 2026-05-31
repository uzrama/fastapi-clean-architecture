from typing import final, override

from redis.asyncio import Redis

from src.application.common.interfaces.cache import CacheGatewayProtocol
from src.domain.exceptions.infrastucture import CacheConnectionError


@final
class RedisGateway(CacheGatewayProtocol):
    """Implement the cache gateway interface using the redis-py library.

    Provide a concrete implementation for monitoring and verifying the
    operational status of the Redis cache service.
    """

    def __init__(self, redis_client: Redis):
        """Initialize the gateway with an active Redis client.

        Args:
            redis_client: The asynchronous Redis client used for
                communication with the cache server.

        """
        self.redis_client = redis_client

    @override
    async def check_connection(self) -> bool:
        """Verify the connectivity to the Redis server.

        Execute a ping command to ensure the cache service is reachable
        and responding.

        Returns:
            bool: True if the server responds to ping, False otherwise.

        """
        try:
            return await self.redis_client.ping()  # pyright: ignore[reportGeneralTypeIssues]
        except CacheConnectionError:
            return False
