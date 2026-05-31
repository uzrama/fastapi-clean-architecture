import uuid
from typing import final, override

from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.users.interfaces.repository import UserRepositoryProtocol
from src.domain.entities.user import UserEntity
from src.infrastructure.database.models.user import User


@final
class UserRepository(UserRepositoryProtocol):
    """Implement the user repository interface using SQLAlchemy.

    Handle data access operations for user entities, translating between
    SQLAlchemy models (for database interaction) and pure domain entities
    (for application logic).
    """

    def __init__(self, session: AsyncSession):
        """Initialize the repository with an asynchronous database session.

        Args:
            session: The SQLAlchemy async session used for executing queries.

        """
        self._session = session

    def _to_entity(self, model: User) -> UserEntity:
        """Convert a SQLAlchemy User model to a domain UserEntity.

        Args:
            model: The SQLAlchemy model instance retrieved from the database.

        Returns:
            UserEntity: The pure domain representation of the user.

        """
        return UserEntity(
            id=model.id,
            email=model.email,
            hashed_password=model.hashed_password,
            full_name=model.full_name,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def _to_model(self, entity: UserEntity) -> User:
        """Convert a domain UserEntity to a SQLAlchemy User model.

        Args:
            entity: The pure domain representation of the user.

        Returns:
            User: The SQLAlchemy model instance for database insertion.

        """
        return User(
            id=entity.id,
            email=entity.email,
            hashed_password=entity.hashed_password,
            full_name=entity.full_name,
            is_active=entity.is_active,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
        )

    @override
    async def add(self, user: UserEntity) -> UserEntity:
        """Persist a newly created user entity to the database.

        Args:
            user: The domain entity representing the new user.

        Returns:
            UserEntity: The persisted user, including database-assigned timestamps.

        """
        db_user = self._to_model(user)
        self._session.add(db_user)
        return self._to_entity(db_user)

    @override
    async def get_by_id(self, user_id: uuid.UUID) -> UserEntity | None:
        """Retrieve a specific user entity by its UUID.

        Args:
            user_id: The UUID of the requested user.

        Returns:
            UserEntity | None: The matching user entity if found, otherwise None.

        """
        stmt = select(User).where(User.id == user_id)
        result = await self._session.execute(stmt)
        db_user = result.scalar_one_or_none()
        return self._to_entity(db_user) if db_user else None

    @override
    async def get_by_email(self, email: str) -> UserEntity | None:
        """Retrieve a specific user entity by its email address.

        Args:
            email: The exact email address of the requested user.

        Returns:
            UserEntity | None: The matching user entity if found, otherwise None.

        """
        stmt = select(User).where(User.email == email)
        result = await self._session.execute(stmt)
        db_user = result.scalar_one_or_none()
        return self._to_entity(db_user) if db_user else None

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
        stmt = select(User).limit(limit).offset(offset).order_by(User.created_at.desc())
        result = await self._session.execute(stmt)
        users = result.scalars().all()
        count_stmt = select(func.count()).select_from(User)
        total = await self._session.scalar(count_stmt) or 0
        return [self._to_entity(u) for u in users], total

    @override
    async def update(self, user: UserEntity) -> UserEntity:
        """Update an existing user record in the database.

        Args:
            user: The updated domain entity.

        Returns:
            UserEntity: The successfully updated user entity.

        """
        stmt = (
            update(User)
            .where(User.id == user.id)
            .values(
                email=user.email,
                hashed_password=user.hashed_password,
                full_name=user.full_name,
                is_active=user.is_active,
            )
            .returning(User)
        )
        result = await self._session.execute(stmt)
        db_user = result.scalar_one()

        return self._to_entity(db_user)

    @override
    async def delete(self, user_id: uuid.UUID) -> None:
        """Remove a user from the database permanently.

        Args:
            user_id: The UUID of the user to be deleted.

        """
        stmt = select(User).where(User.id == user_id)
        result = await self._session.execute(stmt)
        db_user = result.scalar_one_or_none()
        if db_user:
            await self._session.delete(db_user)
