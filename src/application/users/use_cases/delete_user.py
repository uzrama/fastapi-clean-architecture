import logging
import uuid
from typing import final

from src.application.common.interfaces.uow import UnitOfWorkProtocol
from src.domain.exceptions.users import UserNotFoundError

logger = logging.getLogger(__name__)


@final
class DeleteUserUseCase:
    """Handle the business logic for permanently removing a user."""

    def __init__(self, uow: UnitOfWorkProtocol):
        """Initialize the use case with required dependencies."""
        self.uow = uow

    async def execute(self, user_id: uuid.UUID) -> None:
        """Execute the use case to delete a user.

        Args:
            user_id: The unique identifier of the user to delete.

        Raises:
            UserNotFoundError: If no user exists with the provided ID.

        """
        async with self.uow:
            user = await self.uow.users.get_by_id(user_id)
            if not user:
                raise UserNotFoundError()
            await self.uow.users.delete(user_id)
            await self.uow.commit()
            logger.info(f"Deleted user with ID: {user_id}")
