from types import TracebackType
from typing import Protocol, Self

from src.application.users.interfaces.repository import UserRepositoryProtocol


class UnitOfWorkProtocol(Protocol):
    """Define the contract for the Unit of Work pattern.

    Manage transactional boundaries and provide access to repositories
    to ensure atomic operations across multiple data stores.
    """

    @property
    def users(self) -> UserRepositoryProtocol:
        """Access the user repository associated with this unit of work.

        Returns:
            UserRepositoryProtocol: The repository instance for user operations.

        """
        ...

    async def __aenter__(self) -> Self:
        """Enter the transactional context.

        Returns:
            Self: The active unit of work instance.

        """
        ...
        ...

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Exit the transactional context, rolling back on exceptions.

        Args:
            exc_type: The type of the exception raised, if any.
            exc_val: The exception instance raised, if any.
            exc_tb: The traceback of the exception, if any.

        """
        ...

    async def commit(self) -> None:
        """Commit the current transaction to the database."""
        ...

    async def rollback(self) -> None:
        """Roll back the current transaction."""
        ...
