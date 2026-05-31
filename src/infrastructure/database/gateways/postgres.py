from typing import final, override

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.common.interfaces.db import DatabaseGatewayProtocol
from src.domain.exceptions.infrastucture import DatabaseConnectionError


@final
class PostgresGateway(DatabaseGatewayProtocol):
    """Implement the database gateway interface using SQLAlchemy.

    Provide a concrete implementation for monitoring and verifying the
    operational status of the PostgreSQL database.
    """

    def __init__(self, session: AsyncSession):
        """Initialize the gateway with an active asynchronous database session.

        Args:
            session: The SQLAlchemy asynchronous session used to
                execute database commands.

        """
        self.session = session

    @override
    async def check_connection(self) -> bool:
        """Verify the connectivity to the PostgreSQL database.

        Execute a simple 'SELECT 1' query to ensure the database
        engine and connection pool are functioning correctly.

        Returns:
            bool: True if the query executes successfully, False otherwise.

        """
        try:
            await self.session.execute(text("SELECT 1"))
            return True
        except DatabaseConnectionError:
            return False
