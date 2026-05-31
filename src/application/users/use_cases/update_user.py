import logging
import uuid
from typing import final

from src.application.common.interfaces.uow import UnitOfWorkProtocol
from src.application.users.dto.user import UserDetailResponse, UserUpdateRequest
from src.application.users.interfaces.password import PasswordHasherProtocol
from src.domain.exceptions.users import UserNotFoundError

logger = logging.getLogger(__name__)


@final
class UpdateUserUseCase:
    """Handle the business logic for modifying an existing user's details."""

    def __init__(self, uow: UnitOfWorkProtocol, password_hasher: PasswordHasherProtocol):
        """Initialize the use case with required dependencies."""
        self.uow = uow
        self.password_hasher = password_hasher

    async def execute(self, user_id: uuid.UUID, request: UserUpdateRequest) -> UserDetailResponse:
        """Execute the use case to update a user's information.

        Retrieve the user, apply the provided updates (hashing the new password
        if one is provided), and persist the changes.

        Args:
            user_id: The unique identifier of the user to update.
            request: The data transfer object containing the fields to update.

        Returns:
            UserDetailResponse: The updated user's data mapped for external presentation.

        Raises:
            UserNotFoundError: If no user exists with the provided ID.

        """
        async with self.uow:
            user = await self.uow.users.get_by_id(user_id)
            if not user:
                raise UserNotFoundError()
            if request.full_name is not None:
                user.full_name = request.full_name
            if request.password is not None:
                user.hashed_password = self.password_hasher.hash(request.password)
            updated_user = await self.uow.users.update(user)
            await self.uow.commit()

            logger.info(f"Updated user with ID: {updated_user.id}")
            return UserDetailResponse.model_validate(updated_user)
