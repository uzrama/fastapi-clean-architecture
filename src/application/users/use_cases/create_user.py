import logging
import uuid
from typing import final

from src.application.common.interfaces.uow import UnitOfWorkProtocol
from src.application.users.dto.user import (
    SignUpRequest,
    UserDetailResponse,
)
from src.application.users.interfaces.password import PasswordHasherProtocol
from src.domain.entities.user import UserEntity
from src.domain.exceptions.users import UserAlreadyExistsError

logger = logging.getLogger(__name__)


@final
class CreateUserUseCase:
    """Handle the business logic for registering a new user.

    Coordinate the validation of user existence, secure password hashing,
    and persisting the new user entity through the unit of work.
    """

    def __init__(self, uow: UnitOfWorkProtocol, password_hasher: PasswordHasherProtocol):
        """Initialize the use case with required dependencies."""
        self.uow = uow
        self.password_hasher = password_hasher

    async def execute(self, request: SignUpRequest) -> UserDetailResponse:
        """Execute the use case to create a new user.

        Check if the provided email is already registered. If not, hash the
        password, create the user entity, and persist it to the database.

        Args:
            request: The data transfer object containing registration details.

        Returns:
            UserDetailResponse: The created user's data mapped for external presentation.

        Raises:
            UserAlreadyExistsError: If a user with the requested email already exists.

        """
        async with self.uow:
            existing_user = await self.uow.users.get_by_email(request.email)
            if existing_user:
                raise UserAlreadyExistsError()
            hashed_password = self.password_hasher.hash(request.password)
            user_entity = UserEntity(
                id=uuid.uuid4(),
                email=request.email,
                hashed_password=hashed_password,
                full_name=request.full_name,
            )

            created_user = await self.uow.users.add(user_entity)
            await self.uow.commit()

            logger.info(f"Created new user with ID: {created_user.id}")
            return UserDetailResponse.model_validate(created_user)
