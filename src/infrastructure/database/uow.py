from types import TracebackType
from typing import Self, final, override

from sqlalchemy.ext.asyncio import AsyncSession

from src.application.common.interfaces.uow import UnitOfWorkProtocol


@final
class SQLAlchemyUnitOfWork(UnitOfWorkProtocol):
    """Implement the Unit of Work pattern using SQLAlchemy AsyncSession.

    Manage transactional boundaries and provide initialized repositories
    for database operations.
    """

    def __init__(self, session: AsyncSession):
        """Initialize the Unit of Work with a database session."""
        self._session = session
        # self.users = UserRepository(self._session)

    @override
    async def __aenter__(self) -> Self:
        """Enter the transactional context.

        SQLAlchemy AsyncSession begins a transaction automatically when
        queries are executed, but this ensures the context is active.
        """
        return self

    @override
    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Exit the transactional context.

        Roll back the transaction if an exception occurred, otherwise
        leave it pending (requires explicit commit). Finally, close the session.
        """
        if exc_type is not None:
            await self.rollback()

        await self._session.close()

    @override
    async def commit(self) -> None:
        """Commit the current transaction to the database."""
        await self._session.commit()

    @override
    async def rollback(self) -> None:
        """Roll back the current transaction."""
        await self._session.rollback()
