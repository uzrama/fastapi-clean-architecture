import uuid
from typing import final, override

from sqlalchemy import Boolean, String, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.database.models.base import Base
from src.infrastructure.database.models.mixins.timestamp import TimestampMixin


@final
class User(Base, TimestampMixin):
    """SQLAlchemy model for the 'users' table."""

    __tablename__ = "users"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, server_default=text("gen_random_uuid()")
    )
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(1024), nullable=False)
    full_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")

    @override
    def __repr__(self) -> str:
        """Return a string representation of the User instance.

        Provide a clear and concise format for debugging and logging
        purposes, including the essential identifiers.

        Returns:
            str: A formatted string containing the user's email and ID.

        """
        return f"<User(email={self.email}, id={self.id})>"
