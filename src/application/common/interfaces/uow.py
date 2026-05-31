from types import TracebackType
from typing import Protocol, Self


class UnitOfWorkProtocol(Protocol):
    """Define the contract for the Unit of Work pattern.

    Manage transactional boundaries and provide access to repositories
    to ensure atomic operations across multiple data stores.
    """

    async def __aenter__(self) -> Self:
        """Enter the transactional context."""
        ...

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        """Exit the transactional context, rolling back on exceptions."""
        ...

    async def commit(self) -> None:
        """Commit the current transaction to the database."""
        ...

    async def rollback(self) -> None:
        """Roll back the current transaction."""
        ...
