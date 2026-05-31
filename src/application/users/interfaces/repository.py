import uuid
from typing import Protocol, override

from src.application.common.interfaces.repository import BaseRepositoryProtocol
from src.domain.entities.user import UserEntity


class UserRepositoryProtocol(BaseRepositoryProtocol[UserEntity], Protocol):
    """Define the contract for user data access operations.

    Establish the required methods for interacting with user storage,
    ensuring the application core remains independent of the underlying
    database implementation.
    """

    @override
    async def add(self, user: UserEntity) -> UserEntity:
        """Persist a newly created user entity to the storage layer.

        Args:
            user: The domain entity representing the new user.

        Returns:
            UserEntity: The persisted user, including any database-assigned
                attributes such as timestamps.

        """
        ...

    @override
    async def get_by_id(self, user_id: uuid.UUID) -> UserEntity | None:
        """Retrieve a specific user entity by its unique identifier.

        Args:
            user_id: The UUID of the requested user.

        Returns:
            UserEntity | None: The matching user entity if found, otherwise None.

        """
        ...

    async def get_by_email(self, email: str) -> UserEntity | None:
        """Retrieve a specific user entity by its email address.

        This method is primarily utilized during authentication and
        registration flows to verify email uniqueness.

        Args:
            email: The exact email address of the requested user.

        Returns:
            UserEntity | None: The matching user entity if found, otherwise None.

        """
        ...

    @override
    async def get_all(self, limit: int, offset: int) -> tuple[list[UserEntity], int]:
        """Fetch a paginated collection of user entities.

        Args:
            limit: The maximum number of users to return.
            offset: The number of users to skip before returning results.

        Returns:
            tuple[list[UserEntity], int]: A tuple containing the list of
                retrieved users and the total count of users in the system.

        """
        ...

    @override
    async def update(self, user: UserEntity) -> UserEntity:
        """Apply changes from a modified user entity to the storage layer.

        Args:
            user: The updated domain entity.

        Returns:
            UserEntity: The successfully updated user entity.

        """
        ...

    @override
    async def delete(self, user_id: uuid.UUID) -> None:
        """Remove a user from the storage layer permanently.

        Args:
            user_id: The UUID of the user to be deleted.

        """
        ...
