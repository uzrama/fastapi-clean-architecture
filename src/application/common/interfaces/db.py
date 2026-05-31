from typing import Protocol


class DatabaseGatewayProtocol(Protocol):
    """Define the contract for database connectivity checks."""

    async def check_connection(self) -> bool:
        """Verify if the database is reachable.

        Returns:
            bool: True if connection is healthy, False otherwise.

        """
        ...
