
from typing import Protocol


class CacheGatewayProtocol(Protocol):
    """Define the contract for cache connectivity checks."""

    async def check_connection(self) -> bool:
        """Verify if the cache service is reachable.

        Returns:
            bool: True if connection is healthy, False otherwise.

        """
        ...
