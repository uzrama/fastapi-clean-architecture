import uuid
from typing import final

from src.application.common.interfaces.uow import UnitOfWorkProtocol
from src.application.users.dto.user import (
    UserDetailResponse,
)
from src.domain.exceptions.users import UserNotFoundError


@final
class GetUserUseCase:
    """Handle the business logic for retrieving a single user by ID."""

    def __init__(self, uow: UnitOfWorkProtocol):
        """Initialize the use case with required dependencies."""
        self.uow = uow

    async def execute(self, user_id: uuid.UUID) -> UserDetailResponse:
        """Execute the use case to fetch a specific user.

        Args:
            user_id: The unique identifier of the user to retrieve.

        Returns:
            UserDetailResponse: The user's data mapped for external presentation.

        Raises:
            UserNotFoundError: If no user exists with the provided ID.

        """
        async with self.uow:
            user = await self.uow.users.get_by_id(user_id)
            if not user:
                raise UserNotFoundError()
            return UserDetailResponse.model_validate(user)
